#!/usr/bin/env python3
"""Validate an Auto ABAP Delivery approval package (stdlib only).

Usage:
  python validate_approval.py <approval-package.json> [--run-state <run-state.json>]
                              [--allow-placeholder]
Exit 0 = valid, 1 = errors (printed as JSON).
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

HEX64 = re.compile(r'^[0-9a-f]{64}$')
TERMINAL = {'READY_FOR_UAT', 'READY_FOR_MANUAL_TEST', 'BLOCKED_OWNER_DECISION',
            'BLOCKED_TOOLING', 'PAUSED_SAFE', 'FAILED_SAFE', 'CANCELLED'}
APPROVAL = {'AWAITING_APPROVE_AND_START', 'APPROVED_AND_STARTED', 'REVOKED'}
TARGET_FIELDS = ['sid', 'development_client', 'runtime_client', 'package', 'language_version']
PLACEHOLDERS = ('to_be_', 'replace_with')


def is_placeholder(value):
    return isinstance(value, str) and value.lower().startswith(PLACEHOLDERS)


def parse_expiry(value):
    """Return a naive UTC datetime for an ISO-8601 date or date-time, else None."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if len(text) == 10:
        try:
            day = datetime.date.fromisoformat(text)
        except ValueError:
            return None
        return datetime.datetime(day.year, day.month, day.day, 23, 59, 59)
    if text.endswith('Z') or text.endswith('z'):
        text = text[:-1] + '+00:00'
    try:
        stamp = datetime.datetime.fromisoformat(text)
    except ValueError:
        return None
    if stamp.tzinfo is not None:
        stamp = stamp.astimezone(datetime.timezone.utc).replace(tzinfo=None)
    return stamp


def check(pkg, run_state=None, allow_placeholder=False):
    errors = []
    required = ['task_id', 'spec_revision', 'spec_sha256', 'target', 'identity', 'mode',
                'qualified', 'objects', 'team', 'budgets', 'stop_conditions',
                'terminal_target', 'approval']
    if not isinstance(pkg, dict):
        return ['approval package must be a JSON object']
    for key in required:
        if key not in pkg:
            errors.append(f'missing field {key}')
    if errors:
        return errors

    spec_hash = str(pkg.get('spec_sha256', ''))
    if not HEX64.match(spec_hash) and not (allow_placeholder and is_placeholder(spec_hash)):
        errors.append('spec_sha256 must be 64 lowercase hex characters')

    target = pkg.get('target') or {}
    for field in TARGET_FIELDS:
        value = target.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f'target.{field} is required')
        elif not allow_placeholder and is_placeholder(value):
            errors.append(f'target.{field} still a placeholder: {value}')

    identity = pkg.get('identity') or {}
    if identity.get('tool_permission_enforcement') not in ('verified', 'unverified'):
        errors.append('identity.tool_permission_enforcement must be verified or unverified')

    mode = pkg.get('mode')
    if mode not in ('unattended', 'attended'):
        errors.append('mode must be unattended or attended')
    if not isinstance(pkg.get('qualified'), bool):
        errors.append('qualified must be a boolean')
    elif mode == 'unattended':
        if not pkg['qualified']:
            errors.append('unattended requires qualified=true')
        if identity.get('tool_permission_enforcement') != 'verified':
            errors.append('unattended requires identity.tool_permission_enforcement=verified')

    objects = pkg.get('objects') or {}
    for key in ('create', 'change', 'prohibited'):
        if not isinstance(objects.get(key), list):
            errors.append(f'objects.{key} must be a list')
    if isinstance(objects.get('create'), list) and isinstance(objects.get('change'), list) \
            and isinstance(objects.get('prohibited'), list):
        writes = set(objects['create']) | set(objects['change'])
        overlap = writes & set(objects['prohibited'])
        if overlap:
            errors.append(f'object(s) both writable and prohibited: {sorted(overlap)}')

    team = pkg.get('team') or {}
    if team.get('topology') not in ('T0', 'T1', 'T2'):
        errors.append('team.topology must be T0, T1 or T2')
    if team.get('sap_writers') != 1:
        errors.append('team.sap_writers must be exactly 1')

    budgets = pkg.get('budgets') or {}
    repair = budgets.get('repair_hypotheses_per_signature')
    if not isinstance(repair, int) or repair < 1:
        errors.append('budgets.repair_hypotheses_per_signature must be an integer >= 1')
    for key in ('token_limit', 'time_limit_minutes'):
        value = budgets.get(key)
        if value is not None and (not isinstance(value, int) or value < 1):
            errors.append(f'budgets.{key} must be null or an integer >= 1')

    if not isinstance(pkg.get('stop_conditions'), list) or not pkg['stop_conditions']:
        errors.append('stop_conditions must be a non-empty list')

    if pkg.get('terminal_target') not in TERMINAL:
        errors.append(f'invalid terminal_target: {pkg.get("terminal_target")}')
    if pkg.get('approval') not in APPROVAL:
        errors.append(f'invalid approval: {pkg.get("approval")}')

    expires = pkg.get('expires_at')
    if expires is not None:
        stamp = parse_expiry(expires)
        if stamp is None:
            errors.append('expires_at must be an ISO-8601 date or date-time, or null')
        elif stamp <= datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None):
            errors.append('expires_at has passed: approval expired')

    if run_state is not None:
        if pkg.get('spec_revision') != run_state.get('spec_revision'):
            errors.append('spec_revision does not match run-state.json')
        state_hash = run_state.get('spec_sha256')
        if state_hash and pkg.get('spec_sha256') != state_hash:
            errors.append('spec_sha256 does not match run-state.json')
        state_target = run_state.get('target') or {}
        if str(target.get('sid', '')).upper() != str(state_target.get('system', '')).upper():
            errors.append('target.sid does not match run-state target.system')
        if str(target.get('development_client', '')) != str(state_target.get('client', '')):
            errors.append('target.development_client does not match run-state target.client')
        policy = run_state.get('interaction_policy') or {}
        if mode != policy.get('execution_mode'):
            errors.append('mode does not match run-state interaction_policy.execution_mode')
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('approval_package')
    parser.add_argument('--run-state')
    parser.add_argument('--allow-placeholder', action='store_true')
    args = parser.parse_args()
    errors = []
    try:
        pkg = json.loads(Path(args.approval_package).read_text(encoding='utf-8'))
    except Exception as exc:  # noqa: BLE001 - report any read/parse failure
        pkg = None
        errors.append(f'invalid approval package: {exc}')
    run_state = None
    if args.run_state:
        try:
            run_state = json.loads(Path(args.run_state).read_text(encoding='utf-8'))
        except Exception as exc:  # noqa: BLE001
            errors.append(f'invalid run-state: {exc}')
    if pkg is not None:
        errors.extend(check(pkg, run_state, args.allow_placeholder))
    print(json.dumps({'valid': not errors, 'errors': errors}, indent=2))
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
