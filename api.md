# V1

## Customers

Types:

```python
from stigg.types.v1 import (
    CustomerIntegrationResponse,
    CustomerResponse,
    CustomerListResponse,
    CustomerCheckEntitlementResponse,
    CustomerImportResponse,
    CustomerListContractsResponse,
    CustomerListInvoicesResponse,
    CustomerListResourcesResponse,
    CustomerRetrieveEntitlementsResponse,
)
```

Methods:

- <code title="get /api/v1/customers/{id}">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>
- <code title="patch /api/v1/customers/{id}">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">update</a>(id, \*\*<a href="src/stigg/types/v1/customer_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>
- <code title="get /api/v1/customers">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">list</a>(\*\*<a href="src/stigg/types/v1/customer_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_list_response.py">SyncMyCursorIDPage[CustomerListResponse]</a></code>
- <code title="post /api/v1/customers/{id}/archive">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">archive</a>(id) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>
- <code title="get /api/v1/customers/{id}/entitlements/check">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">check_entitlement</a>(id, \*\*<a href="src/stigg/types/v1/customer_check_entitlement_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_check_entitlement_response.py">CustomerCheckEntitlementResponse</a></code>
- <code title="post /api/v1/customers/import">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">import\_</a>(\*\*<a href="src/stigg/types/v1/customer_import_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_import_response.py">CustomerImportResponse</a></code>
- <code title="get /api/v1/customers/{id}/contracts">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">list_contracts</a>(id) -> <a href="./src/stigg/types/v1/customer_list_contracts_response.py">CustomerListContractsResponse</a></code>
- <code title="get /api/v1/customers/{id}/invoices">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">list_invoices</a>(id, \*\*<a href="src/stigg/types/v1/customer_list_invoices_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_list_invoices_response.py">SyncMyCursorIDPage[CustomerListInvoicesResponse]</a></code>
- <code title="get /api/v1/customers/{id}/resources">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">list_resources</a>(id, \*\*<a href="src/stigg/types/v1/customer_list_resources_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_list_resources_response.py">SyncMyCursorIDPage[CustomerListResourcesResponse]</a></code>
- <code title="post /api/v1/customers">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">provision</a>(\*\*<a href="src/stigg/types/v1/customer_provision_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>
- <code title="get /api/v1/customers/{id}/entitlements">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">retrieve_entitlements</a>(id, \*\*<a href="src/stigg/types/v1/customer_retrieve_entitlements_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_retrieve_entitlements_response.py">CustomerRetrieveEntitlementsResponse</a></code>
- <code title="post /api/v1/customers/{id}/unarchive">client.v1.customers.<a href="./src/stigg/resources/v1/customers/customers.py">unarchive</a>(id) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>

### PaymentMethod

Methods:

- <code title="post /api/v1/customers/{id}/payment-method">client.v1.customers.payment_method.<a href="./src/stigg/resources/v1/customers/payment_method.py">attach</a>(id, \*\*<a href="src/stigg/types/v1/customers/payment_method_attach_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>
- <code title="delete /api/v1/customers/{id}/payment-method">client.v1.customers.payment_method.<a href="./src/stigg/resources/v1/customers/payment_method.py">detach</a>(id) -> <a href="./src/stigg/types/v1/customer_response.py">CustomerResponse</a></code>

### PromotionalEntitlements

Types:

```python
from stigg.types.v1.customers import (
    PromotionalEntitlementCreateResponse,
    PromotionalEntitlementListResponse,
    PromotionalEntitlementRevokeResponse,
)
```

Methods:

- <code title="post /api/v1/customers/{id}/promotional-entitlements">client.v1.customers.promotional_entitlements.<a href="./src/stigg/resources/v1/customers/promotional_entitlements.py">create</a>(id, \*\*<a href="src/stigg/types/v1/customers/promotional_entitlement_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/promotional_entitlement_create_response.py">PromotionalEntitlementCreateResponse</a></code>
- <code title="get /api/v1/customers/{id}/promotional-entitlements">client.v1.customers.promotional_entitlements.<a href="./src/stigg/resources/v1/customers/promotional_entitlements.py">list</a>(id, \*\*<a href="src/stigg/types/v1/customers/promotional_entitlement_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/promotional_entitlement_list_response.py">SyncMyCursorIDPage[PromotionalEntitlementListResponse]</a></code>
- <code title="delete /api/v1/customers/{id}/promotional-entitlements/{featureId}">client.v1.customers.promotional_entitlements.<a href="./src/stigg/resources/v1/customers/promotional_entitlements.py">revoke</a>(feature_id, \*, id) -> <a href="./src/stigg/types/v1/customers/promotional_entitlement_revoke_response.py">PromotionalEntitlementRevokeResponse</a></code>

### Integrations

Types:

```python
from stigg.types.v1.customers import IntegrationListResponse
```

Methods:

- <code title="get /api/v1/customers/{id}/integrations/{integrationId}">client.v1.customers.integrations.<a href="./src/stigg/resources/v1/customers/integrations.py">retrieve</a>(integration_id, \*, id) -> <a href="./src/stigg/types/v1/customer_integration_response.py">CustomerIntegrationResponse</a></code>
- <code title="patch /api/v1/customers/{id}/integrations/{integrationId}">client.v1.customers.integrations.<a href="./src/stigg/resources/v1/customers/integrations.py">update</a>(integration_id, \*, id, \*\*<a href="src/stigg/types/v1/customers/integration_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_integration_response.py">CustomerIntegrationResponse</a></code>
- <code title="get /api/v1/customers/{id}/integrations">client.v1.customers.integrations.<a href="./src/stigg/resources/v1/customers/integrations.py">list</a>(id, \*\*<a href="src/stigg/types/v1/customers/integration_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/integration_list_response.py">SyncMyCursorIDPage[IntegrationListResponse]</a></code>
- <code title="post /api/v1/customers/{id}/integrations">client.v1.customers.integrations.<a href="./src/stigg/resources/v1/customers/integrations.py">link</a>(path_id, \*\*<a href="src/stigg/types/v1/customers/integration_link_params.py">params</a>) -> <a href="./src/stigg/types/v1/customer_integration_response.py">CustomerIntegrationResponse</a></code>
- <code title="delete /api/v1/customers/{id}/integrations/{integrationId}">client.v1.customers.integrations.<a href="./src/stigg/resources/v1/customers/integrations.py">unlink</a>(integration_id, \*, id) -> <a href="./src/stigg/types/v1/customer_integration_response.py">CustomerIntegrationResponse</a></code>

### Entities

Types:

```python
from stigg.types.v1.customers import (
    EntityRetrieveResponse,
    EntityListResponse,
    EntityArchiveResponse,
    EntityUpsertResponse,
)
```

Methods:

- <code title="get /api/v1/customers/{id}/entities/{entityId}">client.v1.customers.entities.<a href="./src/stigg/resources/v1/customers/entities/entities.py">retrieve</a>(entity_id, \*, id, \*\*<a href="src/stigg/types/v1/customers/entity_retrieve_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entity_retrieve_response.py">EntityRetrieveResponse</a></code>
- <code title="get /api/v1/customers/{id}/entities">client.v1.customers.entities.<a href="./src/stigg/resources/v1/customers/entities/entities.py">list</a>(id, \*\*<a href="src/stigg/types/v1/customers/entity_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entity_list_response.py">SyncMyCursorIDPage[EntityListResponse]</a></code>
- <code title="post /api/v1/customers/{id}/entities/archive">client.v1.customers.entities.<a href="./src/stigg/resources/v1/customers/entities/entities.py">archive</a>(id, \*\*<a href="src/stigg/types/v1/customers/entity_archive_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entity_archive_response.py">EntityArchiveResponse</a></code>
- <code title="put /api/v1/customers/{id}/entities">client.v1.customers.entities.<a href="./src/stigg/resources/v1/customers/entities/entities.py">upsert</a>(id, \*\*<a href="src/stigg/types/v1/customers/entity_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entity_upsert_response.py">EntityUpsertResponse</a></code>

#### Entitlements

Types:

```python
from stigg.types.v1.customers.entities import EntitlementListResponse, EntitlementUpsertResponse
```

Methods:

- <code title="get /api/v1/customers/{id}/entities/entitlements">client.v1.customers.entities.entitlements.<a href="./src/stigg/resources/v1/customers/entities/entitlements.py">list</a>(id, \*\*<a href="src/stigg/types/v1/customers/entities/entitlement_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entities/entitlement_list_response.py">SyncMyCursorIDPage[EntitlementListResponse]</a></code>
- <code title="put /api/v1/customers/{id}/entities/entitlements">client.v1.customers.entities.entitlements.<a href="./src/stigg/resources/v1/customers/entities/entitlements.py">upsert</a>(id, \*\*<a href="src/stigg/types/v1/customers/entities/entitlement_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1/customers/entities/entitlement_upsert_response.py">EntitlementUpsertResponse</a></code>

## Subscriptions

Types:

```python
from stigg.types.v1 import (
    Subscription,
    SubscriptionListResponse,
    SubscriptionImportResponse,
    SubscriptionPreviewResponse,
    SubscriptionProvisionResponse,
)
```

Methods:

- <code title="get /api/v1/subscriptions/{id}">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>
- <code title="patch /api/v1/subscriptions/{id}">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">update</a>(id, \*\*<a href="src/stigg/types/v1/subscription_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>
- <code title="get /api/v1/subscriptions">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">list</a>(\*\*<a href="src/stigg/types/v1/subscription_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription_list_response.py">SyncMyCursorIDPage[SubscriptionListResponse]</a></code>
- <code title="post /api/v1/subscriptions/{id}/cancel">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">cancel</a>(id, \*\*<a href="src/stigg/types/v1/subscription_cancel_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>
- <code title="post /api/v1/subscriptions/{id}/delegate">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">delegate</a>(id, \*\*<a href="src/stigg/types/v1/subscription_delegate_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>
- <code title="post /api/v1/subscriptions/import">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">import\_</a>(\*\*<a href="src/stigg/types/v1/subscription_import_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription_import_response.py">SubscriptionImportResponse</a></code>
- <code title="post /api/v1/subscriptions/{id}/migrate">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">migrate</a>(id, \*\*<a href="src/stigg/types/v1/subscription_migrate_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>
- <code title="post /api/v1/subscriptions/preview">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">preview</a>(\*\*<a href="src/stigg/types/v1/subscription_preview_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription_preview_response.py">SubscriptionPreviewResponse</a></code>
- <code title="post /api/v1/subscriptions">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">provision</a>(\*\*<a href="src/stigg/types/v1/subscription_provision_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription_provision_response.py">SubscriptionProvisionResponse</a></code>
- <code title="post /api/v1/subscriptions/{id}/transfer">client.v1.subscriptions.<a href="./src/stigg/resources/v1/subscriptions/subscriptions.py">transfer</a>(id, \*\*<a href="src/stigg/types/v1/subscription_transfer_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscription.py">Subscription</a></code>

### FutureUpdate

Types:

```python
from stigg.types.v1.subscriptions import CancelSubscription
```

Methods:

- <code title="delete /api/v1/subscriptions/{id}/future-update/pending-payment">client.v1.subscriptions.future_update.<a href="./src/stigg/resources/v1/subscriptions/future_update.py">cancel_pending_payment</a>(id) -> <a href="./src/stigg/types/v1/subscriptions/cancel_subscription.py">CancelSubscription</a></code>
- <code title="delete /api/v1/subscriptions/{id}/future-update/schedule">client.v1.subscriptions.future_update.<a href="./src/stigg/resources/v1/subscriptions/future_update.py">cancel_schedule</a>(id) -> <a href="./src/stigg/types/v1/subscriptions/cancel_subscription.py">CancelSubscription</a></code>

### Usage

Types:

```python
from stigg.types.v1.subscriptions import UsageChargeUsageResponse, UsageSyncResponse
```

Methods:

- <code title="post /api/v1/subscriptions/{id}/usage/charge">client.v1.subscriptions.usage.<a href="./src/stigg/resources/v1/subscriptions/usage.py">charge_usage</a>(id, \*\*<a href="src/stigg/types/v1/subscriptions/usage_charge_usage_params.py">params</a>) -> <a href="./src/stigg/types/v1/subscriptions/usage_charge_usage_response.py">UsageChargeUsageResponse</a></code>
- <code title="post /api/v1/subscriptions/{id}/usage/sync">client.v1.subscriptions.usage.<a href="./src/stigg/resources/v1/subscriptions/usage.py">sync</a>(id) -> <a href="./src/stigg/types/v1/subscriptions/usage_sync_response.py">UsageSyncResponse</a></code>

### Invoice

Types:

```python
from stigg.types.v1.subscriptions import InvoiceMarkAsPaidResponse
```

Methods:

- <code title="post /api/v1/subscriptions/{id}/invoice/paid">client.v1.subscriptions.invoice.<a href="./src/stigg/resources/v1/subscriptions/invoice.py">mark_as_paid</a>(id) -> <a href="./src/stigg/types/v1/subscriptions/invoice_mark_as_paid_response.py">InvoiceMarkAsPaidResponse</a></code>

## Coupons

Types:

```python
from stigg.types.v1 import Coupon, CouponListResponse
```

Methods:

- <code title="post /api/v1/coupons">client.v1.coupons.<a href="./src/stigg/resources/v1/coupons.py">create</a>(\*\*<a href="src/stigg/types/v1/coupon_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/coupon.py">Coupon</a></code>
- <code title="get /api/v1/coupons/{id}">client.v1.coupons.<a href="./src/stigg/resources/v1/coupons.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/coupon.py">Coupon</a></code>
- <code title="get /api/v1/coupons">client.v1.coupons.<a href="./src/stigg/resources/v1/coupons.py">list</a>(\*\*<a href="src/stigg/types/v1/coupon_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/coupon_list_response.py">SyncMyCursorIDPage[CouponListResponse]</a></code>
- <code title="post /api/v1/coupons/{id}/archive">client.v1.coupons.<a href="./src/stigg/resources/v1/coupons.py">archive_coupon</a>(id) -> <a href="./src/stigg/types/v1/coupon.py">Coupon</a></code>
- <code title="patch /api/v1/coupons/{id}">client.v1.coupons.<a href="./src/stigg/resources/v1/coupons.py">update_coupon</a>(id, \*\*<a href="src/stigg/types/v1/coupon_update_coupon_params.py">params</a>) -> <a href="./src/stigg/types/v1/coupon.py">Coupon</a></code>

## Events

Types:

```python
from stigg.types.v1 import EventEstimateResponse, EventReportResponse
```

Methods:

- <code title="post /api/v1/events/estimate">client.v1.events.<a href="./src/stigg/resources/v1/events/events.py">estimate</a>(\*\*<a href="src/stigg/types/v1/event_estimate_params.py">params</a>) -> <a href="./src/stigg/types/v1/event_estimate_response.py">EventEstimateResponse</a></code>
- <code title="post /api/v1/events">client.v1.events.<a href="./src/stigg/resources/v1/events/events.py">report</a>(\*\*<a href="src/stigg/types/v1/event_report_params.py">params</a>) -> <a href="./src/stigg/types/v1/event_report_response.py">EventReportResponse</a></code>

### DataExport

Types:

```python
from stigg.types.v1.events import DataExportListModelsResponse, DataExportTriggerSyncResponse
```

Methods:

- <code title="get /api/v1/data-export/models">client.v1.events.data_export.<a href="./src/stigg/resources/v1/events/data_export/data_export.py">list_models</a>() -> <a href="./src/stigg/types/v1/events/data_export_list_models_response.py">DataExportListModelsResponse</a></code>
- <code title="post /api/v1/data-export/sync">client.v1.events.data_export.<a href="./src/stigg/resources/v1/events/data_export/data_export.py">trigger_sync</a>(\*\*<a href="src/stigg/types/v1/events/data_export_trigger_sync_params.py">params</a>) -> <a href="./src/stigg/types/v1/events/data_export_trigger_sync_response.py">DataExportTriggerSyncResponse</a></code>

#### Destinations

Types:

```python
from stigg.types.v1.events.data_export import (
    DestinationCreateResponse,
    DestinationDeleteResponse,
    DestinationUpdateSelectionResponse,
)
```

Methods:

- <code title="post /api/v1/data-export/destinations">client.v1.events.data_export.destinations.<a href="./src/stigg/resources/v1/events/data_export/destinations.py">create</a>(\*\*<a href="src/stigg/types/v1/events/data_export/destination_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/events/data_export/destination_create_response.py">DestinationCreateResponse</a></code>
- <code title="delete /api/v1/data-export/destinations/{destinationId}">client.v1.events.data_export.destinations.<a href="./src/stigg/resources/v1/events/data_export/destinations.py">delete</a>(destination_id) -> <a href="./src/stigg/types/v1/events/data_export/destination_delete_response.py">DestinationDeleteResponse</a></code>
- <code title="patch /api/v1/data-export/destinations/{destinationId}">client.v1.events.data_export.destinations.<a href="./src/stigg/resources/v1/events/data_export/destinations.py">update_selection</a>(destination_id, \*\*<a href="src/stigg/types/v1/events/data_export/destination_update_selection_params.py">params</a>) -> <a href="./src/stigg/types/v1/events/data_export/destination_update_selection_response.py">DestinationUpdateSelectionResponse</a></code>

### Beta

#### Customers

Types:

```python
from stigg.types.v1.events.beta import CustomerRetrieveGovernanceResponse
```

Methods:

- <code title="get /api/v1-beta/customers/{id}/governance">client.v1.events.beta.customers.<a href="./src/stigg/resources/v1/events/beta/customers.py">retrieve_governance</a>(id, \*\*<a href="src/stigg/types/v1/events/beta/customer_retrieve_governance_params.py">params</a>) -> <a href="./src/stigg/types/v1/events/beta/customer_retrieve_governance_response.py">CustomerRetrieveGovernanceResponse</a></code>

## Credits

Types:

```python
from stigg.types.v1 import (
    CreditGetAutoRechargeResponse,
    CreditGetUsageResponse,
    CreditListLedgerResponse,
)
```

Methods:

- <code title="get /api/v1/credits/auto-recharge">client.v1.credits.<a href="./src/stigg/resources/v1/credits/credits.py">get_auto_recharge</a>(\*\*<a href="src/stigg/types/v1/credit_get_auto_recharge_params.py">params</a>) -> <a href="./src/stigg/types/v1/credit_get_auto_recharge_response.py">CreditGetAutoRechargeResponse</a></code>
- <code title="get /api/v1/credits/usage">client.v1.credits.<a href="./src/stigg/resources/v1/credits/credits.py">get_usage</a>(\*\*<a href="src/stigg/types/v1/credit_get_usage_params.py">params</a>) -> <a href="./src/stigg/types/v1/credit_get_usage_response.py">CreditGetUsageResponse</a></code>
- <code title="get /api/v1/credits/ledger">client.v1.credits.<a href="./src/stigg/resources/v1/credits/credits.py">list_ledger</a>(\*\*<a href="src/stigg/types/v1/credit_list_ledger_params.py">params</a>) -> <a href="./src/stigg/types/v1/credit_list_ledger_response.py">SyncMyCursorIDPage[CreditListLedgerResponse]</a></code>

### Grants

Types:

```python
from stigg.types.v1.credits import CreditGrantResponse, GrantListResponse
```

Methods:

- <code title="post /api/v1/credits/grants">client.v1.credits.grants.<a href="./src/stigg/resources/v1/credits/grants.py">create</a>(\*\*<a href="src/stigg/types/v1/credits/grant_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/credit_grant_response.py">CreditGrantResponse</a></code>
- <code title="get /api/v1/credits/grants">client.v1.credits.grants.<a href="./src/stigg/resources/v1/credits/grants.py">list</a>(\*\*<a href="src/stigg/types/v1/credits/grant_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/grant_list_response.py">SyncMyCursorIDPage[GrantListResponse]</a></code>
- <code title="post /api/v1/credits/grants/{id}/void">client.v1.credits.grants.<a href="./src/stigg/resources/v1/credits/grants.py">void</a>(id) -> <a href="./src/stigg/types/v1/credits/credit_grant_response.py">CreditGrantResponse</a></code>

### CustomCurrencies

Types:

```python
from stigg.types.v1.credits import (
    CustomCurrencyResponse,
    CustomCurrencyListResponse,
    CustomCurrencyListAssociatedEntitiesResponse,
)
```

Methods:

- <code title="post /api/v1/credits/custom-currencies">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">create</a>(\*\*<a href="src/stigg/types/v1/credits/custom_currency_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/custom_currency_response.py">CustomCurrencyResponse</a></code>
- <code title="patch /api/v1/credits/custom-currencies/{currencyId}">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">update</a>(currency_id, \*\*<a href="src/stigg/types/v1/credits/custom_currency_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/custom_currency_response.py">CustomCurrencyResponse</a></code>
- <code title="get /api/v1/credits/custom-currencies">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">list</a>(\*\*<a href="src/stigg/types/v1/credits/custom_currency_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/custom_currency_list_response.py">SyncMyCursorIDPage[CustomCurrencyListResponse]</a></code>
- <code title="post /api/v1/credits/custom-currencies/{currencyId}/archive">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">archive</a>(currency_id) -> <a href="./src/stigg/types/v1/credits/custom_currency_response.py">CustomCurrencyResponse</a></code>
- <code title="get /api/v1/credits/custom-currencies/{currencyId}/associated-entities">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">list_associated_entities</a>(currency_id) -> <a href="./src/stigg/types/v1/credits/custom_currency_list_associated_entities_response.py">CustomCurrencyListAssociatedEntitiesResponse</a></code>
- <code title="post /api/v1/credits/custom-currencies/{currencyId}/unarchive">client.v1.credits.custom_currencies.<a href="./src/stigg/resources/v1/credits/custom_currencies.py">unarchive</a>(currency_id) -> <a href="./src/stigg/types/v1/credits/custom_currency_response.py">CustomCurrencyResponse</a></code>

### Consumption

Types:

```python
from stigg.types.v1.credits import ConsumptionConsumeResponse, ConsumptionConsumeAsyncResponse
```

Methods:

- <code title="post /api/v1/credits/consumption">client.v1.credits.consumption.<a href="./src/stigg/resources/v1/credits/consumption.py">consume</a>(\*\*<a href="src/stigg/types/v1/credits/consumption_consume_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/consumption_consume_response.py">ConsumptionConsumeResponse</a></code>
- <code title="post /api/v1/credits/consumption/async">client.v1.credits.consumption.<a href="./src/stigg/resources/v1/credits/consumption.py">consume_async</a>(\*\*<a href="src/stigg/types/v1/credits/consumption_consume_async_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/consumption_consume_async_response.py">ConsumptionConsumeAsyncResponse</a></code>

### Reservations

Types:

```python
from stigg.types.v1.credits import ReservationReleaseResponse
```

Methods:

- <code title="post /api/v1/credits/reservations/{reservationId}/release">client.v1.credits.reservations.<a href="./src/stigg/resources/v1/credits/reservations.py">release</a>(reservation_id, \*\*<a href="src/stigg/types/v1/credits/reservation_release_params.py">params</a>) -> <a href="./src/stigg/types/v1/credits/reservation_release_response.py">ReservationReleaseResponse</a></code>

## Features

Types:

```python
from stigg.types.v1 import Feature, FeatureListFeaturesResponse
```

Methods:

- <code title="post /api/v1/features/{id}/archive">client.v1.features.<a href="./src/stigg/resources/v1/features.py">archive_feature</a>(id) -> <a href="./src/stigg/types/v1/feature.py">Feature</a></code>
- <code title="post /api/v1/features">client.v1.features.<a href="./src/stigg/resources/v1/features.py">create_feature</a>(\*\*<a href="src/stigg/types/v1/feature_create_feature_params.py">params</a>) -> <a href="./src/stigg/types/v1/feature.py">Feature</a></code>
- <code title="get /api/v1/features">client.v1.features.<a href="./src/stigg/resources/v1/features.py">list_features</a>(\*\*<a href="src/stigg/types/v1/feature_list_features_params.py">params</a>) -> <a href="./src/stigg/types/v1/feature_list_features_response.py">SyncMyCursorIDPage[FeatureListFeaturesResponse]</a></code>
- <code title="get /api/v1/features/{id}">client.v1.features.<a href="./src/stigg/resources/v1/features.py">retrieve_feature</a>(id) -> <a href="./src/stigg/types/v1/feature.py">Feature</a></code>
- <code title="post /api/v1/features/{id}/unarchive">client.v1.features.<a href="./src/stigg/resources/v1/features.py">unarchive_feature</a>(id) -> <a href="./src/stigg/types/v1/feature.py">Feature</a></code>
- <code title="patch /api/v1/features/{id}">client.v1.features.<a href="./src/stigg/resources/v1/features.py">update_feature</a>(id, \*\*<a href="src/stigg/types/v1/feature_update_feature_params.py">params</a>) -> <a href="./src/stigg/types/v1/feature.py">Feature</a></code>

## Addons

Types:

```python
from stigg.types.v1 import (
    Addon,
    AddonListResponse,
    AddonListChargesResponse,
    AddonPublishResponse,
    AddonRemoveDraftResponse,
)
```

Methods:

- <code title="post /api/v1/addons">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">create</a>(\*\*<a href="src/stigg/types/v1/addon_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/addon.py">Addon</a></code>
- <code title="get /api/v1/addons/{id}">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/addon.py">Addon</a></code>
- <code title="patch /api/v1/addons/{id}">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">update</a>(id, \*\*<a href="src/stigg/types/v1/addon_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/addon.py">Addon</a></code>
- <code title="get /api/v1/addons">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">list</a>(\*\*<a href="src/stigg/types/v1/addon_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/addon_list_response.py">SyncMyCursorIDPage[AddonListResponse]</a></code>
- <code title="post /api/v1/addons/{id}/archive">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">archive</a>(id) -> <a href="./src/stigg/types/v1/addon.py">Addon</a></code>
- <code title="post /api/v1/addons/{id}/draft">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">create_draft</a>(id) -> <a href="./src/stigg/types/v1/addon.py">Addon</a></code>
- <code title="get /api/v1/addons/{id}/charges">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">list_charges</a>(id, \*\*<a href="src/stigg/types/v1/addon_list_charges_params.py">params</a>) -> <a href="./src/stigg/types/v1/addon_list_charges_response.py">SyncMyCursorIDPage[AddonListChargesResponse]</a></code>
- <code title="post /api/v1/addons/{id}/publish">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">publish</a>(id, \*\*<a href="src/stigg/types/v1/addon_publish_params.py">params</a>) -> <a href="./src/stigg/types/v1/addon_publish_response.py">AddonPublishResponse</a></code>
- <code title="delete /api/v1/addons/{id}/draft">client.v1.addons.<a href="./src/stigg/resources/v1/addons/addons.py">remove_draft</a>(id) -> <a href="./src/stigg/types/v1/addon_remove_draft_response.py">AddonRemoveDraftResponse</a></code>

### Entitlements

Types:

```python
from stigg.types.v1.addons import (
    AddonPackageEntitlement,
    EntitlementCreateResponse,
    EntitlementListResponse,
)
```

Methods:

- <code title="post /api/v1/addons/{addonId}/entitlements">client.v1.addons.entitlements.<a href="./src/stigg/resources/v1/addons/entitlements.py">create</a>(addon_id, \*\*<a href="src/stigg/types/v1/addons/entitlement_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/addons/entitlement_create_response.py">EntitlementCreateResponse</a></code>
- <code title="patch /api/v1/addons/{addonId}/entitlements/{id}">client.v1.addons.entitlements.<a href="./src/stigg/resources/v1/addons/entitlements.py">update</a>(id, \*, addon_id, \*\*<a href="src/stigg/types/v1/addons/entitlement_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/addons/addon_package_entitlement.py">AddonPackageEntitlement</a></code>
- <code title="get /api/v1/addons/{addonId}/entitlements">client.v1.addons.entitlements.<a href="./src/stigg/resources/v1/addons/entitlements.py">list</a>(addon_id) -> <a href="./src/stigg/types/v1/addons/entitlement_list_response.py">EntitlementListResponse</a></code>
- <code title="delete /api/v1/addons/{addonId}/entitlements/{id}">client.v1.addons.entitlements.<a href="./src/stigg/resources/v1/addons/entitlements.py">delete</a>(id, \*, addon_id) -> <a href="./src/stigg/types/v1/addons/addon_package_entitlement.py">AddonPackageEntitlement</a></code>

## Plans

Types:

```python
from stigg.types.v1 import (
    Plan,
    PlanListResponse,
    PlanListChargesResponse,
    PlanListOverageChargesResponse,
    PlanPublishResponse,
    PlanRemoveDraftResponse,
)
```

Methods:

- <code title="post /api/v1/plans">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">create</a>(\*\*<a href="src/stigg/types/v1/plan_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan.py">Plan</a></code>
- <code title="get /api/v1/plans/{id}">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/plan.py">Plan</a></code>
- <code title="patch /api/v1/plans/{id}">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">update</a>(id, \*\*<a href="src/stigg/types/v1/plan_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan.py">Plan</a></code>
- <code title="get /api/v1/plans">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">list</a>(\*\*<a href="src/stigg/types/v1/plan_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan_list_response.py">SyncMyCursorIDPage[PlanListResponse]</a></code>
- <code title="post /api/v1/plans/{id}/archive">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">archive</a>(id) -> <a href="./src/stigg/types/v1/plan.py">Plan</a></code>
- <code title="post /api/v1/plans/{id}/draft">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">create_draft</a>(id) -> <a href="./src/stigg/types/v1/plan.py">Plan</a></code>
- <code title="get /api/v1/plans/{id}/charges">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">list_charges</a>(id, \*\*<a href="src/stigg/types/v1/plan_list_charges_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan_list_charges_response.py">SyncMyCursorIDPage[PlanListChargesResponse]</a></code>
- <code title="get /api/v1/plans/{id}/overage-charges">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">list_overage_charges</a>(id, \*\*<a href="src/stigg/types/v1/plan_list_overage_charges_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan_list_overage_charges_response.py">SyncMyCursorIDPage[PlanListOverageChargesResponse]</a></code>
- <code title="post /api/v1/plans/{id}/publish">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">publish</a>(id, \*\*<a href="src/stigg/types/v1/plan_publish_params.py">params</a>) -> <a href="./src/stigg/types/v1/plan_publish_response.py">PlanPublishResponse</a></code>
- <code title="delete /api/v1/plans/{id}/draft">client.v1.plans.<a href="./src/stigg/resources/v1/plans/plans.py">remove_draft</a>(id) -> <a href="./src/stigg/types/v1/plan_remove_draft_response.py">PlanRemoveDraftResponse</a></code>

### Entitlements

Types:

```python
from stigg.types.v1.plans import PlanEntitlement, EntitlementCreateResponse, EntitlementListResponse
```

Methods:

- <code title="post /api/v1/plans/{planId}/entitlements">client.v1.plans.entitlements.<a href="./src/stigg/resources/v1/plans/entitlements.py">create</a>(plan_id, \*\*<a href="src/stigg/types/v1/plans/entitlement_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/plans/entitlement_create_response.py">EntitlementCreateResponse</a></code>
- <code title="patch /api/v1/plans/{planId}/entitlements/{id}">client.v1.plans.entitlements.<a href="./src/stigg/resources/v1/plans/entitlements.py">update</a>(id, \*, plan_id, \*\*<a href="src/stigg/types/v1/plans/entitlement_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/plans/plan_entitlement.py">PlanEntitlement</a></code>
- <code title="get /api/v1/plans/{planId}/entitlements">client.v1.plans.entitlements.<a href="./src/stigg/resources/v1/plans/entitlements.py">list</a>(plan_id) -> <a href="./src/stigg/types/v1/plans/entitlement_list_response.py">EntitlementListResponse</a></code>
- <code title="delete /api/v1/plans/{planId}/entitlements/{id}">client.v1.plans.entitlements.<a href="./src/stigg/resources/v1/plans/entitlements.py">delete</a>(id, \*, plan_id) -> <a href="./src/stigg/types/v1/plans/plan_entitlement.py">PlanEntitlement</a></code>

## Usage

Types:

```python
from stigg.types.v1 import UsageEstimateResponse, UsageHistoryResponse, UsageReportResponse
```

Methods:

- <code title="post /api/v1/usage/estimate">client.v1.usage.<a href="./src/stigg/resources/v1/usage.py">estimate</a>(\*\*<a href="src/stigg/types/v1/usage_estimate_params.py">params</a>) -> <a href="./src/stigg/types/v1/usage_estimate_response.py">UsageEstimateResponse</a></code>
- <code title="get /api/v1/usage/{customerId}/history/{featureId}">client.v1.usage.<a href="./src/stigg/resources/v1/usage.py">history</a>(feature_id, \*, customer_id, \*\*<a href="src/stigg/types/v1/usage_history_params.py">params</a>) -> <a href="./src/stigg/types/v1/usage_history_response.py">UsageHistoryResponse</a></code>
- <code title="post /api/v1/usage">client.v1.usage.<a href="./src/stigg/resources/v1/usage.py">report</a>(\*\*<a href="src/stigg/types/v1/usage_report_params.py">params</a>) -> <a href="./src/stigg/types/v1/usage_report_response.py">UsageReportResponse</a></code>

## Products

Types:

```python
from stigg.types.v1 import Product, ProductListProductsResponse
```

Methods:

- <code title="post /api/v1/products/{id}/archive">client.v1.products.<a href="./src/stigg/resources/v1/products.py">archive_product</a>(id) -> <a href="./src/stigg/types/v1/product.py">Product</a></code>
- <code title="post /api/v1/products">client.v1.products.<a href="./src/stigg/resources/v1/products.py">create_product</a>(\*\*<a href="src/stigg/types/v1/product_create_product_params.py">params</a>) -> <a href="./src/stigg/types/v1/product.py">Product</a></code>
- <code title="post /api/v1/products/{id}/duplicate">client.v1.products.<a href="./src/stigg/resources/v1/products.py">duplicate_product</a>(id, \*\*<a href="src/stigg/types/v1/product_duplicate_product_params.py">params</a>) -> <a href="./src/stigg/types/v1/product.py">Product</a></code>
- <code title="get /api/v1/products">client.v1.products.<a href="./src/stigg/resources/v1/products.py">list_products</a>(\*\*<a href="src/stigg/types/v1/product_list_products_params.py">params</a>) -> <a href="./src/stigg/types/v1/product_list_products_response.py">SyncMyCursorIDPage[ProductListProductsResponse]</a></code>
- <code title="post /api/v1/products/{id}/unarchive">client.v1.products.<a href="./src/stigg/resources/v1/products.py">unarchive_product</a>(id) -> <a href="./src/stigg/types/v1/product.py">Product</a></code>
- <code title="patch /api/v1/products/{id}">client.v1.products.<a href="./src/stigg/resources/v1/products.py">update_product</a>(id, \*\*<a href="src/stigg/types/v1/product_update_product_params.py">params</a>) -> <a href="./src/stigg/types/v1/product.py">Product</a></code>

## Contracts

Types:

```python
from stigg.types.v1 import (
    ContractCreateResponse,
    ContractRetrieveResponse,
    ContractUpdateResponse,
    ContractListResponse,
    ContractDeleteResponse,
)
```

Methods:

- <code title="post /api/v1/contracts">client.v1.contracts.<a href="./src/stigg/resources/v1/contracts.py">create</a>(\*\*<a href="src/stigg/types/v1/contract_create_params.py">params</a>) -> <a href="./src/stigg/types/v1/contract_create_response.py">ContractCreateResponse</a></code>
- <code title="get /api/v1/contracts/{id}">client.v1.contracts.<a href="./src/stigg/resources/v1/contracts.py">retrieve</a>(id) -> <a href="./src/stigg/types/v1/contract_retrieve_response.py">ContractRetrieveResponse</a></code>
- <code title="patch /api/v1/contracts/{id}">client.v1.contracts.<a href="./src/stigg/resources/v1/contracts.py">update</a>(id, \*\*<a href="src/stigg/types/v1/contract_update_params.py">params</a>) -> <a href="./src/stigg/types/v1/contract_update_response.py">ContractUpdateResponse</a></code>
- <code title="get /api/v1/contracts">client.v1.contracts.<a href="./src/stigg/resources/v1/contracts.py">list</a>(\*\*<a href="src/stigg/types/v1/contract_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/contract_list_response.py">SyncMyCursorIDPage[ContractListResponse]</a></code>
- <code title="post /api/v1/contracts/{id}/archive">client.v1.contracts.<a href="./src/stigg/resources/v1/contracts.py">delete</a>(id) -> <a href="./src/stigg/types/v1/contract_delete_response.py">ContractDeleteResponse</a></code>

## EntityTypes

Types:

```python
from stigg.types.v1 import (
    EntityTypeListResponse,
    EntityTypeArchiveResponse,
    EntityTypeCheckActiveEntitiesResponse,
    EntityTypeUpsertResponse,
)
```

Methods:

- <code title="get /api/v1/entity-types">client.v1.entity_types.<a href="./src/stigg/resources/v1/entity_types.py">list</a>(\*\*<a href="src/stigg/types/v1/entity_type_list_params.py">params</a>) -> <a href="./src/stigg/types/v1/entity_type_list_response.py">SyncMyCursorIDPage[EntityTypeListResponse]</a></code>
- <code title="post /api/v1/entity-types/archive">client.v1.entity_types.<a href="./src/stigg/resources/v1/entity_types.py">archive</a>(\*\*<a href="src/stigg/types/v1/entity_type_archive_params.py">params</a>) -> <a href="./src/stigg/types/v1/entity_type_archive_response.py">EntityTypeArchiveResponse</a></code>
- <code title="get /api/v1/entity-types/{id}/has-active-entities">client.v1.entity_types.<a href="./src/stigg/resources/v1/entity_types.py">check_active_entities</a>(id) -> <a href="./src/stigg/types/v1/entity_type_check_active_entities_response.py">EntityTypeCheckActiveEntitiesResponse</a></code>
- <code title="put /api/v1/entity-types">client.v1.entity_types.<a href="./src/stigg/resources/v1/entity_types.py">upsert</a>(\*\*<a href="src/stigg/types/v1/entity_type_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1/entity_type_upsert_response.py">EntityTypeUpsertResponse</a></code>

# V1Beta

## Customers

### Entitlements

Types:

```python
from stigg.types.v1_beta.customers import EntitlementCheckResponse
```

Methods:

- <code title="get /api/v1-beta/customers/{id}/entitlements/check">client.v1_beta.customers.entitlements.<a href="./src/stigg/resources/v1_beta/customers/entitlements.py">check</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/entitlement_check_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entitlement_check_response.py">EntitlementCheckResponse</a></code>

### Entities

Types:

```python
from stigg.types.v1_beta.customers import (
    EntityRetrieveResponse,
    EntityListResponse,
    EntityArchiveResponse,
    EntityUnarchiveResponse,
    EntityUpsertResponse,
)
```

Methods:

- <code title="get /api/v1-beta/customers/{id}/entities/{entityId}">client.v1_beta.customers.entities.<a href="./src/stigg/resources/v1_beta/customers/entities.py">retrieve</a>(entity_id, \*, id, \*\*<a href="src/stigg/types/v1_beta/customers/entity_retrieve_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entity_retrieve_response.py">EntityRetrieveResponse</a></code>
- <code title="get /api/v1-beta/customers/{id}/entities">client.v1_beta.customers.entities.<a href="./src/stigg/resources/v1_beta/customers/entities.py">list</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/entity_list_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entity_list_response.py">SyncMyCursorIDPage[EntityListResponse]</a></code>
- <code title="post /api/v1-beta/customers/{id}/entities/archive">client.v1_beta.customers.entities.<a href="./src/stigg/resources/v1_beta/customers/entities.py">archive</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/entity_archive_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entity_archive_response.py">EntityArchiveResponse</a></code>
- <code title="post /api/v1-beta/customers/{id}/entities/unarchive">client.v1_beta.customers.entities.<a href="./src/stigg/resources/v1_beta/customers/entities.py">unarchive</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/entity_unarchive_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entity_unarchive_response.py">EntityUnarchiveResponse</a></code>
- <code title="put /api/v1-beta/customers/{id}/entities">client.v1_beta.customers.entities.<a href="./src/stigg/resources/v1_beta/customers/entities.py">upsert</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/entity_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/entity_upsert_response.py">EntityUpsertResponse</a></code>

### Assignments

Types:

```python
from stigg.types.v1_beta.customers import AssignmentListResponse, AssignmentUpsertResponse
```

Methods:

- <code title="get /api/v1-beta/customers/{id}/assignments">client.v1_beta.customers.assignments.<a href="./src/stigg/resources/v1_beta/customers/assignments.py">list</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/assignment_list_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/assignment_list_response.py">SyncMyCursorIDPage[AssignmentListResponse]</a></code>
- <code title="put /api/v1-beta/customers/{id}/assignments">client.v1_beta.customers.assignments.<a href="./src/stigg/resources/v1_beta/customers/assignments.py">upsert</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/assignment_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/assignment_upsert_response.py">AssignmentUpsertResponse</a></code>

### Governance

Types:

```python
from stigg.types.v1_beta.customers import GovernanceListResponse
```

Methods:

- <code title="get /api/v1-beta/customers/{id}/governance">client.v1_beta.customers.governance.<a href="./src/stigg/resources/v1_beta/customers/governance.py">list</a>(id, \*\*<a href="src/stigg/types/v1_beta/customers/governance_list_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/customers/governance_list_response.py">SyncMyCursorIDPage[GovernanceListResponse]</a></code>

## EntityTypes

Types:

```python
from stigg.types.v1_beta import EntityTypeListResponse, EntityTypeUpsertResponse
```

Methods:

- <code title="get /api/v1-beta/entity-types">client.v1_beta.entity_types.<a href="./src/stigg/resources/v1_beta/entity_types.py">list</a>(\*\*<a href="src/stigg/types/v1_beta/entity_type_list_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/entity_type_list_response.py">SyncMyCursorIDPage[EntityTypeListResponse]</a></code>
- <code title="put /api/v1-beta/entity-types">client.v1_beta.entity_types.<a href="./src/stigg/resources/v1_beta/entity_types.py">upsert</a>(\*\*<a href="src/stigg/types/v1_beta/entity_type_upsert_params.py">params</a>) -> <a href="./src/stigg/types/v1_beta/entity_type_upsert_response.py">EntityTypeUpsertResponse</a></code>

# V2

## Usage

Types:

```python
from stigg.types.v2 import UsageReportResponse
```

Methods:

- <code title="post /api/v2/usage">client.v2.usage.<a href="./src/stigg/resources/v2/usage.py">report</a>(\*\*<a href="src/stigg/types/v2/usage_report_params.py">params</a>) -> <a href="./src/stigg/types/v2/usage_report_response.py">UsageReportResponse</a></code>
