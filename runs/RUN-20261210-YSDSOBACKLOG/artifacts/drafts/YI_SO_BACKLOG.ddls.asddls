@AbapCatalog.viewEnhancementCategory: [#NONE]
@AccessControl.authorizationCheck: #CHECK
@EndUserText.label: 'Sales order backlog - interface view'
@Metadata.ignorePropagatedAnnotations: true
@ObjectModel.usageType: { dataClass: #TRANSACTIONAL, serviceQuality: #B, sizeCategory: #L }
@ObjectModel.supportedCapabilities: [ #SQL_DATA_SOURCE, #CDS_MODELING_DATA_SOURCE ]

define view entity YI_SO_BACKLOG
  as select from I_SalesDocumentItem
{
  key I_SalesDocumentItem.SalesDocument,
  key I_SalesDocumentItem.SalesDocumentItem,

      I_SalesDocumentItem.SalesDocumentType,
      _SalesDocument.SalesOrganization,
      _SalesDocument.SoldToParty,
      _SalesDocument._SoldToParty.CustomerName,

      @Semantics.systemDate.createdAt: true
      _SalesDocument.CreationDate,
      _SalesDocument.RequestedDeliveryDate,
      $session.system_date                                                            as KeyDate,

      I_SalesDocumentItem.Material,
      I_SalesDocumentItem.SalesDocumentItemText,

      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      I_SalesDocumentItem.OrderQuantity,
      I_SalesDocumentItem.OrderQuantityUnit,
      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      I_SalesDocumentItem.ConfdDelivQtyInOrderQtyUnit,
      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      I_SalesDocumentItem.OrderQuantity - I_SalesDocumentItem.ConfdDelivQtyInOrderQtyUnit as OpenQuantity,

      @Semantics.amount.currencyCode: 'TransactionCurrency'
      I_SalesDocumentItem.NetAmount,
      I_SalesDocumentItem.TransactionCurrency,

      case when _SalesDocument.RequestedDeliveryDate < $session.system_date
           then days_between( _SalesDocument.RequestedDeliveryDate, $session.system_date )
           else 0 end                                                                 as OverdueDays,

      case when _SalesDocument.RequestedDeliveryDate < $session.system_date
                and days_between( _SalesDocument.RequestedDeliveryDate, $session.system_date ) >= 30 then 'CRITICAL'
           when _SalesDocument.RequestedDeliveryDate < $session.system_date
                and days_between( _SalesDocument.RequestedDeliveryDate, $session.system_date ) >= 7  then 'WARNING'
           else 'OPEN' end                                                            as BacklogBand,

      case when _SalesDocument.RequestedDeliveryDate < $session.system_date
                and days_between( _SalesDocument.RequestedDeliveryDate, $session.system_date ) >= 30 then 1
           when _SalesDocument.RequestedDeliveryDate < $session.system_date
                and days_between( _SalesDocument.RequestedDeliveryDate, $session.system_date ) >= 7  then 2
           else 3 end                                                                 as BacklogCriticality
}
where I_SalesDocumentItem.SalesDocumentRjcnReason = ''
  and I_SalesDocumentItem.OrderQuantity - I_SalesDocumentItem.ConfdDelivQtyInOrderQtyUnit > 0
