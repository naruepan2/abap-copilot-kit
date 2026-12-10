@AbapCatalog.viewEnhancementCategory: [ #NONE ]

@AccessControl.authorizationCheck: #CHECK

@EndUserText.label: 'Sales order backlog - projection view'

@Metadata.allowExtensions: true
@Metadata.ignorePropagatedAnnotations: true

@ObjectModel.usageType: { dataClass: #TRANSACTIONAL, serviceQuality: #B, sizeCategory: #L }

@Search.searchable: true

define view entity YC_SO_BACKLOG
  as select from YI_SO_BACKLOG

{
  key SalesDocument,
  key SalesDocumentItem,

      SalesDocumentType,
      SalesOrganization,
      SoldToParty,
      CustomerName,
      CreationDate,
      RequestedDeliveryDate,
      KeyDate,
      Material,
      SalesDocumentItemText,

      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      OrderQuantity,

      OrderQuantityUnit,

      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      ConfdDelivQtyInOrderQtyUnit,

      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'
      OpenQuantity,

      @Semantics.amount.currencyCode: 'TransactionCurrency'
      NetAmount,

      TransactionCurrency,
      OverdueDays,
      BacklogBand,
      BacklogCriticality
}
