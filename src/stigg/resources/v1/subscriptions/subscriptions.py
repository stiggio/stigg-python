# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .usage import (
    UsageResource,
    AsyncUsageResource,
    UsageResourceWithRawResponse,
    AsyncUsageResourceWithRawResponse,
    UsageResourceWithStreamingResponse,
    AsyncUsageResourceWithStreamingResponse,
)
from .invoice import (
    InvoiceResource,
    AsyncInvoiceResource,
    InvoiceResourceWithRawResponse,
    AsyncInvoiceResourceWithRawResponse,
    InvoiceResourceWithStreamingResponse,
    AsyncInvoiceResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ...._compat import cached_property
from ....types.v1 import (
    subscription_list_params,
    subscription_cancel_params,
    subscription_import_params,
    subscription_update_params,
    subscription_migrate_params,
    subscription_preview_params,
    subscription_delegate_params,
    subscription_transfer_params,
    subscription_provision_params,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncMyCursorIDPage, AsyncMyCursorIDPage
from .future_update import (
    FutureUpdateResource,
    AsyncFutureUpdateResource,
    FutureUpdateResourceWithRawResponse,
    AsyncFutureUpdateResourceWithRawResponse,
    FutureUpdateResourceWithStreamingResponse,
    AsyncFutureUpdateResourceWithStreamingResponse,
)
from ...._base_client import AsyncPaginator, make_request_options
from ....types.v1.subscription import Subscription
from ....types.v1.subscription_list_response import SubscriptionListResponse
from ....types.v1.subscription_import_response import SubscriptionImportResponse
from ....types.v1.subscription_preview_response import SubscriptionPreviewResponse
from ....types.v1.subscription_provision_response import SubscriptionProvisionResponse

__all__ = ["SubscriptionsResource", "AsyncSubscriptionsResource"]


class SubscriptionsResource(SyncAPIResource):
    @cached_property
    def future_update(self) -> FutureUpdateResource:
        """Operations related to subscriptions"""
        return FutureUpdateResource(self._client)

    @cached_property
    def usage(self) -> UsageResource:
        """Operations related to subscriptions"""
        return UsageResource(self._client)

    @cached_property
    def invoice(self) -> InvoiceResource:
        """Operations related to subscriptions"""
        return InvoiceResource(self._client)

    @cached_property
    def with_raw_response(self) -> SubscriptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return SubscriptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SubscriptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return SubscriptionsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Subscription:
        """
        Retrieves a subscription by its unique identifier, including plan details,
        billing period, status, and add-ons.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._get(
            path_template("/api/v1/subscriptions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Subscription,
        )

    def update(
        self,
        id: str,
        *,
        addons: Iterable[subscription_update_params.Addon] | Omit = omit,
        applied_coupon: subscription_update_params.AppliedCoupon | Omit = omit,
        await_payment_confirmation: bool | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_information: subscription_update_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        budget: Optional[subscription_update_params.Budget] | Omit = omit,
        cancellation_date: Union[str, datetime, None] | Omit = omit,
        charges: Iterable[subscription_update_params.Charge] | Omit = omit,
        entitlements: Iterable[subscription_update_params.Entitlement] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        minimum_spend: Optional[subscription_update_params.MinimumSpend] | Omit = omit,
        price_overrides: Iterable[subscription_update_params.PriceOverride] | Omit = omit,
        promotion_code: str | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        trial_end_date: Union[str, datetime] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Updates an active subscription's properties including billing period, add-ons,
        unit quantities, and discounts. This is a partial update — only the fields
        present in the request body change. Object fields such as `metadata` are
        replaced wholesale rather than merged, and list fields such as `addons` and
        `priceOverrides` must be sent in full: any existing item that isn't included in
        the array is removed from the subscription. Changes classified as a downgrade
        may be scheduled for the end of the current billing period instead of applying
        immediately, depending on your update scheduling configuration.

        Args:
          await_payment_confirmation: Await payment confirmation

          cancellation_date: Subscription cancellation date

          metadata: Additional metadata for the subscription, stored as an arbitrary flat key-value
              object.

          minimum_spend: Minimum spend amount

          promotion_code: Promotion code

          salesforce_id: Salesforce ID

          trial_end_date: Subscription trial end date

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._patch(
            path_template("/api/v1/subscriptions/{id}", id=id),
            body=maybe_transform(
                {
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "budget": budget,
                    "cancellation_date": cancellation_date,
                    "charges": charges,
                    "entitlements": entitlements,
                    "metadata": metadata,
                    "minimum_spend": minimum_spend,
                    "price_overrides": price_overrides,
                    "promotion_code": promotion_code,
                    "salesforce_id": salesforce_id,
                    "schedule_strategy": schedule_strategy,
                    "trial_end_date": trial_end_date,
                },
                subscription_update_params.SubscriptionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: subscription_list_params.CreatedAt | Omit = omit,
        customer_id: str | Omit = omit,
        limit: int | Omit = omit,
        plan_id: str | Omit = omit,
        pricing_type: List[Literal["FREE", "PAID", "CUSTOM"]] | Omit = omit,
        resource_id: str | Omit = omit,
        status: List[Literal["PAYMENT_PENDING", "ACTIVE", "EXPIRED", "IN_TRIAL", "CANCELED", "NOT_STARTED"]]
        | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMyCursorIDPage[SubscriptionListResponse]:
        """
        Retrieves a paginated list of subscriptions, with optional filters for customer,
        status, and plan.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          customer_id: Filter by customer ID

          limit: Maximum number of items to return

          plan_id: Filter by plan ID

          pricing_type: Filter by pricing type. Supports comma-separated values for multiple types

          resource_id: Filter by resource ID

          status: Filter by subscription status. Supports comma-separated values for multiple
              statuses

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._get_api_list(
            "/api/v1/subscriptions",
            page=SyncMyCursorIDPage[SubscriptionListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "created_at": created_at,
                        "customer_id": customer_id,
                        "limit": limit,
                        "plan_id": plan_id,
                        "pricing_type": pricing_type,
                        "resource_id": resource_id,
                        "status": status,
                    },
                    subscription_list_params.SubscriptionListParams,
                ),
            ),
            model=SubscriptionListResponse,
        )

    def cancel(
        self,
        id: str,
        *,
        cancellation_action: Literal["DEFAULT", "REVOKE_ENTITLEMENTS"] | Omit = omit,
        cancellation_time: Literal["END_OF_BILLING_PERIOD", "IMMEDIATE", "SPECIFIC_DATE"] | Omit = omit,
        end_date: Union[str, datetime] | Omit = omit,
        prorate: bool | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Cancels an active subscription, either immediately or at a specified time such
        as end of billing period.

        Args:
          cancellation_action: Action on cancellation (downgrade or revoke)

          cancellation_time: When to cancel (immediate, period end, or date)

          end_date: Subscription end date

          prorate: If set, enables or disables prorating of credits on subscription cancellation.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/api/v1/subscriptions/{id}/cancel", id=id),
            body=maybe_transform(
                {
                    "cancellation_action": cancellation_action,
                    "cancellation_time": cancellation_time,
                    "end_date": end_date,
                    "prorate": prorate,
                },
                subscription_cancel_params.SubscriptionCancelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def delegate(
        self,
        id: str,
        *,
        target_customer_id: str,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Delegates a subscription to a different customer, who becomes responsible for
        managing it. The original customer remains the paying customer for this
        subscription, unless payment was already delegated to the target customer, in
        which case the target customer becomes the paying customer as well.

        Args:
          target_customer_id: The unique identifier of the customer who will manage this subscription going
              forward. This customer must already exist in your Stigg account. The paying
              customer for the subscription does not change as a result of this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/api/v1/subscriptions/{id}/delegate", id=id),
            body=maybe_transform(
                {"target_customer_id": target_customer_id}, subscription_delegate_params.SubscriptionDelegateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def import_(
        self,
        *,
        subscriptions: Iterable[subscription_import_params.Subscription],
        integration_id: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionImportResponse:
        """Imports multiple subscriptions in bulk.

        Used for migrating subscription data
        from external systems.

        Args:
          subscriptions: List of subscription objects to import

          integration_id: Integration ID to use for importing subscriptions

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/api/v1/subscriptions/import",
            body=maybe_transform(
                {
                    "subscriptions": subscriptions,
                    "integration_id": integration_id,
                },
                subscription_import_params.SubscriptionImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionImportResponse,
        )

    def migrate(
        self,
        id: str,
        *,
        subscription_migration_time: Literal["END_OF_BILLING_PERIOD", "IMMEDIATE"] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Migrates a subscription to the latest published version of its plan or add-ons.
        Handles prorated charges or credits automatically.

        Args:
          subscription_migration_time: When to migrate (immediate or period end)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/api/v1/subscriptions/{id}/migrate", id=id),
            body=maybe_transform(
                {"subscription_migration_time": subscription_migration_time},
                subscription_migrate_params.SubscriptionMigrateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def preview(
        self,
        *,
        customer_id: str,
        plan_id: str,
        addons: Iterable[subscription_preview_params.Addon] | Omit = omit,
        applied_coupon: subscription_preview_params.AppliedCoupon | Omit = omit,
        billable_features: Iterable[subscription_preview_params.BillableFeature] | Omit = omit,
        billing_country_code: str | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_information: subscription_preview_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        charges: Iterable[subscription_preview_params.Charge] | Omit = omit,
        paying_customer_id: str | Omit = omit,
        resource_id: str | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        start_date: Union[str, datetime] | Omit = omit,
        trial_override_configuration: subscription_preview_params.TrialOverrideConfiguration | Omit = omit,
        unit_quantity: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionPreviewResponse:
        """
        Previews the pricing impact of creating or updating a subscription without
        making changes. Returns estimated costs, taxes, and proration details.

        Args:
          customer_id: Customer ID

          plan_id: Plan ID

          addons: Addons to include

          applied_coupon: Coupon or discount to apply

          billable_features: Billable features with quantities

          billing_country_code: Country code selecting a localized price, or "eu" for the European Union group
              you map countries into; the default price applies when none matches

          billing_cycle_anchor: Billing cycle anchor behavior for the subscription

          billing_information: Billing and tax configuration

          billing_period: Billing period (MONTHLY or ANNUALLY)

          charges: One-time or recurring charges

          paying_customer_id: Paying customer ID for delegated billing

          resource_id: Resource ID for multi-instance subscriptions

          schedule_strategy: When to apply subscription changes

          start_date: Subscription start date

          trial_override_configuration: Trial period override settings

          unit_quantity: Unit quantity for per-unit pricing. Minimum is 0 (zero is allowed).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/api/v1/subscriptions/preview",
            body=maybe_transform(
                {
                    "customer_id": customer_id,
                    "plan_id": plan_id,
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "billable_features": billable_features,
                    "billing_country_code": billing_country_code,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "charges": charges,
                    "paying_customer_id": paying_customer_id,
                    "resource_id": resource_id,
                    "schedule_strategy": schedule_strategy,
                    "start_date": start_date,
                    "trial_override_configuration": trial_override_configuration,
                    "unit_quantity": unit_quantity,
                },
                subscription_preview_params.SubscriptionPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionPreviewResponse,
        )

    def provision(
        self,
        *,
        customer_id: str,
        plan_id: str,
        id: str | Omit = omit,
        addons: Iterable[subscription_provision_params.Addon] | Omit = omit,
        applied_coupon: subscription_provision_params.AppliedCoupon | Omit = omit,
        await_payment_confirmation: bool | Omit = omit,
        billing_country_code: Optional[str] | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        billing_information: subscription_provision_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        budget: Optional[subscription_provision_params.Budget] | Omit = omit,
        cancellation_date: Union[str, datetime] | Omit = omit,
        charges: Iterable[subscription_provision_params.Charge] | Omit = omit,
        checkout_options: subscription_provision_params.CheckoutOptions | Omit = omit,
        entitlements: Iterable[subscription_provision_params.Entitlement] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        minimum_spend: Optional[subscription_provision_params.MinimumSpend] | Omit = omit,
        paying_customer_id: Optional[str] | Omit = omit,
        payment_collection_method: Literal["CHARGE", "INVOICE", "NONE"] | Omit = omit,
        price_overrides: Iterable[subscription_provision_params.PriceOverride] | Omit = omit,
        resource_id: Optional[str] | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        start_date: Union[str, datetime] | Omit = omit,
        trial_override_configuration: subscription_provision_params.TrialOverrideConfiguration | Omit = omit,
        unit_quantity: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionProvisionResponse:
        """Creates a new subscription for an existing customer.

        When payment is required
        and no payment method exists, returns a checkout URL.

        Args:
          customer_id: Customer ID to provision the subscription for

          plan_id: Plan ID to provision

          id: Unique identifier for the subscription

          applied_coupon: Coupon configuration

          await_payment_confirmation: Whether to wait for payment confirmation before returning the subscription

          billing_country_code: The country code used to select a localized price, or "eu" for the European
              Union group you map countries into, falling back to the default price when none
              matches

          billing_cycle_anchor: Billing cycle anchor behavior for the subscription

          billing_id: External billing system identifier

          billing_period: Billing period (MONTHLY or ANNUALLY)

          cancellation_date: Subscription cancellation date

          checkout_options: Checkout page configuration for payment collection

          metadata: Additional metadata for the subscription, stored as an arbitrary flat key-value
              object.

          minimum_spend: Minimum spend amount

          paying_customer_id: Optional paying customer ID for split billing scenarios

          payment_collection_method: How payments should be collected for this subscription

          resource_id: Optional resource ID for multi-instance subscriptions

          salesforce_id: Salesforce ID

          schedule_strategy: Strategy for scheduling subscription changes

          start_date: Subscription start date

          trial_override_configuration: Trial period override settings

          unit_quantity: Unit quantity for per-unit pricing. Minimum is 0 (zero is allowed).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/api/v1/subscriptions",
            body=maybe_transform(
                {
                    "customer_id": customer_id,
                    "plan_id": plan_id,
                    "id": id,
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_country_code": billing_country_code,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_id": billing_id,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "budget": budget,
                    "cancellation_date": cancellation_date,
                    "charges": charges,
                    "checkout_options": checkout_options,
                    "entitlements": entitlements,
                    "metadata": metadata,
                    "minimum_spend": minimum_spend,
                    "paying_customer_id": paying_customer_id,
                    "payment_collection_method": payment_collection_method,
                    "price_overrides": price_overrides,
                    "resource_id": resource_id,
                    "salesforce_id": salesforce_id,
                    "schedule_strategy": schedule_strategy,
                    "start_date": start_date,
                    "trial_override_configuration": trial_override_configuration,
                    "unit_quantity": unit_quantity,
                },
                subscription_provision_params.SubscriptionProvisionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionProvisionResponse,
        )

    def transfer(
        self,
        id: str,
        *,
        destination_resource_id: str,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Transfers a subscription to a different resource ID.

        Used for multi-resource
        products where subscriptions apply to specific entities like websites or apps.

        Args:
          destination_resource_id: Resource ID to transfer the subscription to

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/api/v1/subscriptions/{id}/transfer", id=id),
            body=maybe_transform(
                {"destination_resource_id": destination_resource_id},
                subscription_transfer_params.SubscriptionTransferParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )


class AsyncSubscriptionsResource(AsyncAPIResource):
    @cached_property
    def future_update(self) -> AsyncFutureUpdateResource:
        """Operations related to subscriptions"""
        return AsyncFutureUpdateResource(self._client)

    @cached_property
    def usage(self) -> AsyncUsageResource:
        """Operations related to subscriptions"""
        return AsyncUsageResource(self._client)

    @cached_property
    def invoice(self) -> AsyncInvoiceResource:
        """Operations related to subscriptions"""
        return AsyncInvoiceResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncSubscriptionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSubscriptionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSubscriptionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncSubscriptionsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Subscription:
        """
        Retrieves a subscription by its unique identifier, including plan details,
        billing period, status, and add-ons.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._get(
            path_template("/api/v1/subscriptions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Subscription,
        )

    async def update(
        self,
        id: str,
        *,
        addons: Iterable[subscription_update_params.Addon] | Omit = omit,
        applied_coupon: subscription_update_params.AppliedCoupon | Omit = omit,
        await_payment_confirmation: bool | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_information: subscription_update_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        budget: Optional[subscription_update_params.Budget] | Omit = omit,
        cancellation_date: Union[str, datetime, None] | Omit = omit,
        charges: Iterable[subscription_update_params.Charge] | Omit = omit,
        entitlements: Iterable[subscription_update_params.Entitlement] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        minimum_spend: Optional[subscription_update_params.MinimumSpend] | Omit = omit,
        price_overrides: Iterable[subscription_update_params.PriceOverride] | Omit = omit,
        promotion_code: str | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        trial_end_date: Union[str, datetime] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Updates an active subscription's properties including billing period, add-ons,
        unit quantities, and discounts. This is a partial update — only the fields
        present in the request body change. Object fields such as `metadata` are
        replaced wholesale rather than merged, and list fields such as `addons` and
        `priceOverrides` must be sent in full: any existing item that isn't included in
        the array is removed from the subscription. Changes classified as a downgrade
        may be scheduled for the end of the current billing period instead of applying
        immediately, depending on your update scheduling configuration.

        Args:
          await_payment_confirmation: Await payment confirmation

          cancellation_date: Subscription cancellation date

          metadata: Additional metadata for the subscription, stored as an arbitrary flat key-value
              object.

          minimum_spend: Minimum spend amount

          promotion_code: Promotion code

          salesforce_id: Salesforce ID

          trial_end_date: Subscription trial end date

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._patch(
            path_template("/api/v1/subscriptions/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "budget": budget,
                    "cancellation_date": cancellation_date,
                    "charges": charges,
                    "entitlements": entitlements,
                    "metadata": metadata,
                    "minimum_spend": minimum_spend,
                    "price_overrides": price_overrides,
                    "promotion_code": promotion_code,
                    "salesforce_id": salesforce_id,
                    "schedule_strategy": schedule_strategy,
                    "trial_end_date": trial_end_date,
                },
                subscription_update_params.SubscriptionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: subscription_list_params.CreatedAt | Omit = omit,
        customer_id: str | Omit = omit,
        limit: int | Omit = omit,
        plan_id: str | Omit = omit,
        pricing_type: List[Literal["FREE", "PAID", "CUSTOM"]] | Omit = omit,
        resource_id: str | Omit = omit,
        status: List[Literal["PAYMENT_PENDING", "ACTIVE", "EXPIRED", "IN_TRIAL", "CANCELED", "NOT_STARTED"]]
        | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SubscriptionListResponse, AsyncMyCursorIDPage[SubscriptionListResponse]]:
        """
        Retrieves a paginated list of subscriptions, with optional filters for customer,
        status, and plan.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          customer_id: Filter by customer ID

          limit: Maximum number of items to return

          plan_id: Filter by plan ID

          pricing_type: Filter by pricing type. Supports comma-separated values for multiple types

          resource_id: Filter by resource ID

          status: Filter by subscription status. Supports comma-separated values for multiple
              statuses

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._get_api_list(
            "/api/v1/subscriptions",
            page=AsyncMyCursorIDPage[SubscriptionListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "created_at": created_at,
                        "customer_id": customer_id,
                        "limit": limit,
                        "plan_id": plan_id,
                        "pricing_type": pricing_type,
                        "resource_id": resource_id,
                        "status": status,
                    },
                    subscription_list_params.SubscriptionListParams,
                ),
            ),
            model=SubscriptionListResponse,
        )

    async def cancel(
        self,
        id: str,
        *,
        cancellation_action: Literal["DEFAULT", "REVOKE_ENTITLEMENTS"] | Omit = omit,
        cancellation_time: Literal["END_OF_BILLING_PERIOD", "IMMEDIATE", "SPECIFIC_DATE"] | Omit = omit,
        end_date: Union[str, datetime] | Omit = omit,
        prorate: bool | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Cancels an active subscription, either immediately or at a specified time such
        as end of billing period.

        Args:
          cancellation_action: Action on cancellation (downgrade or revoke)

          cancellation_time: When to cancel (immediate, period end, or date)

          end_date: Subscription end date

          prorate: If set, enables or disables prorating of credits on subscription cancellation.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/api/v1/subscriptions/{id}/cancel", id=id),
            body=await async_maybe_transform(
                {
                    "cancellation_action": cancellation_action,
                    "cancellation_time": cancellation_time,
                    "end_date": end_date,
                    "prorate": prorate,
                },
                subscription_cancel_params.SubscriptionCancelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    async def delegate(
        self,
        id: str,
        *,
        target_customer_id: str,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Delegates a subscription to a different customer, who becomes responsible for
        managing it. The original customer remains the paying customer for this
        subscription, unless payment was already delegated to the target customer, in
        which case the target customer becomes the paying customer as well.

        Args:
          target_customer_id: The unique identifier of the customer who will manage this subscription going
              forward. This customer must already exist in your Stigg account. The paying
              customer for the subscription does not change as a result of this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/api/v1/subscriptions/{id}/delegate", id=id),
            body=await async_maybe_transform(
                {"target_customer_id": target_customer_id}, subscription_delegate_params.SubscriptionDelegateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    async def import_(
        self,
        *,
        subscriptions: Iterable[subscription_import_params.Subscription],
        integration_id: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionImportResponse:
        """Imports multiple subscriptions in bulk.

        Used for migrating subscription data
        from external systems.

        Args:
          subscriptions: List of subscription objects to import

          integration_id: Integration ID to use for importing subscriptions

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/api/v1/subscriptions/import",
            body=await async_maybe_transform(
                {
                    "subscriptions": subscriptions,
                    "integration_id": integration_id,
                },
                subscription_import_params.SubscriptionImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionImportResponse,
        )

    async def migrate(
        self,
        id: str,
        *,
        subscription_migration_time: Literal["END_OF_BILLING_PERIOD", "IMMEDIATE"] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """
        Migrates a subscription to the latest published version of its plan or add-ons.
        Handles prorated charges or credits automatically.

        Args:
          subscription_migration_time: When to migrate (immediate or period end)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/api/v1/subscriptions/{id}/migrate", id=id),
            body=await async_maybe_transform(
                {"subscription_migration_time": subscription_migration_time},
                subscription_migrate_params.SubscriptionMigrateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )

    async def preview(
        self,
        *,
        customer_id: str,
        plan_id: str,
        addons: Iterable[subscription_preview_params.Addon] | Omit = omit,
        applied_coupon: subscription_preview_params.AppliedCoupon | Omit = omit,
        billable_features: Iterable[subscription_preview_params.BillableFeature] | Omit = omit,
        billing_country_code: str | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_information: subscription_preview_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        charges: Iterable[subscription_preview_params.Charge] | Omit = omit,
        paying_customer_id: str | Omit = omit,
        resource_id: str | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        start_date: Union[str, datetime] | Omit = omit,
        trial_override_configuration: subscription_preview_params.TrialOverrideConfiguration | Omit = omit,
        unit_quantity: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionPreviewResponse:
        """
        Previews the pricing impact of creating or updating a subscription without
        making changes. Returns estimated costs, taxes, and proration details.

        Args:
          customer_id: Customer ID

          plan_id: Plan ID

          addons: Addons to include

          applied_coupon: Coupon or discount to apply

          billable_features: Billable features with quantities

          billing_country_code: Country code selecting a localized price, or "eu" for the European Union group
              you map countries into; the default price applies when none matches

          billing_cycle_anchor: Billing cycle anchor behavior for the subscription

          billing_information: Billing and tax configuration

          billing_period: Billing period (MONTHLY or ANNUALLY)

          charges: One-time or recurring charges

          paying_customer_id: Paying customer ID for delegated billing

          resource_id: Resource ID for multi-instance subscriptions

          schedule_strategy: When to apply subscription changes

          start_date: Subscription start date

          trial_override_configuration: Trial period override settings

          unit_quantity: Unit quantity for per-unit pricing. Minimum is 0 (zero is allowed).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/api/v1/subscriptions/preview",
            body=await async_maybe_transform(
                {
                    "customer_id": customer_id,
                    "plan_id": plan_id,
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "billable_features": billable_features,
                    "billing_country_code": billing_country_code,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "charges": charges,
                    "paying_customer_id": paying_customer_id,
                    "resource_id": resource_id,
                    "schedule_strategy": schedule_strategy,
                    "start_date": start_date,
                    "trial_override_configuration": trial_override_configuration,
                    "unit_quantity": unit_quantity,
                },
                subscription_preview_params.SubscriptionPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionPreviewResponse,
        )

    async def provision(
        self,
        *,
        customer_id: str,
        plan_id: str,
        id: str | Omit = omit,
        addons: Iterable[subscription_provision_params.Addon] | Omit = omit,
        applied_coupon: subscription_provision_params.AppliedCoupon | Omit = omit,
        await_payment_confirmation: bool | Omit = omit,
        billing_country_code: Optional[str] | Omit = omit,
        billing_cycle_anchor: Literal["UNCHANGED", "NOW"] | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        billing_information: subscription_provision_params.BillingInformation | Omit = omit,
        billing_period: Literal["MONTHLY", "ANNUALLY"] | Omit = omit,
        budget: Optional[subscription_provision_params.Budget] | Omit = omit,
        cancellation_date: Union[str, datetime] | Omit = omit,
        charges: Iterable[subscription_provision_params.Charge] | Omit = omit,
        checkout_options: subscription_provision_params.CheckoutOptions | Omit = omit,
        entitlements: Iterable[subscription_provision_params.Entitlement] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        minimum_spend: Optional[subscription_provision_params.MinimumSpend] | Omit = omit,
        paying_customer_id: Optional[str] | Omit = omit,
        payment_collection_method: Literal["CHARGE", "INVOICE", "NONE"] | Omit = omit,
        price_overrides: Iterable[subscription_provision_params.PriceOverride] | Omit = omit,
        resource_id: Optional[str] | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        schedule_strategy: Literal["END_OF_BILLING_PERIOD", "END_OF_BILLING_MONTH", "IMMEDIATE"] | Omit = omit,
        start_date: Union[str, datetime] | Omit = omit,
        trial_override_configuration: subscription_provision_params.TrialOverrideConfiguration | Omit = omit,
        unit_quantity: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> SubscriptionProvisionResponse:
        """Creates a new subscription for an existing customer.

        When payment is required
        and no payment method exists, returns a checkout URL.

        Args:
          customer_id: Customer ID to provision the subscription for

          plan_id: Plan ID to provision

          id: Unique identifier for the subscription

          applied_coupon: Coupon configuration

          await_payment_confirmation: Whether to wait for payment confirmation before returning the subscription

          billing_country_code: The country code used to select a localized price, or "eu" for the European
              Union group you map countries into, falling back to the default price when none
              matches

          billing_cycle_anchor: Billing cycle anchor behavior for the subscription

          billing_id: External billing system identifier

          billing_period: Billing period (MONTHLY or ANNUALLY)

          cancellation_date: Subscription cancellation date

          checkout_options: Checkout page configuration for payment collection

          metadata: Additional metadata for the subscription, stored as an arbitrary flat key-value
              object.

          minimum_spend: Minimum spend amount

          paying_customer_id: Optional paying customer ID for split billing scenarios

          payment_collection_method: How payments should be collected for this subscription

          resource_id: Optional resource ID for multi-instance subscriptions

          salesforce_id: Salesforce ID

          schedule_strategy: Strategy for scheduling subscription changes

          start_date: Subscription start date

          trial_override_configuration: Trial period override settings

          unit_quantity: Unit quantity for per-unit pricing. Minimum is 0 (zero is allowed).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/api/v1/subscriptions",
            body=await async_maybe_transform(
                {
                    "customer_id": customer_id,
                    "plan_id": plan_id,
                    "id": id,
                    "addons": addons,
                    "applied_coupon": applied_coupon,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_country_code": billing_country_code,
                    "billing_cycle_anchor": billing_cycle_anchor,
                    "billing_id": billing_id,
                    "billing_information": billing_information,
                    "billing_period": billing_period,
                    "budget": budget,
                    "cancellation_date": cancellation_date,
                    "charges": charges,
                    "checkout_options": checkout_options,
                    "entitlements": entitlements,
                    "metadata": metadata,
                    "minimum_spend": minimum_spend,
                    "paying_customer_id": paying_customer_id,
                    "payment_collection_method": payment_collection_method,
                    "price_overrides": price_overrides,
                    "resource_id": resource_id,
                    "salesforce_id": salesforce_id,
                    "schedule_strategy": schedule_strategy,
                    "start_date": start_date,
                    "trial_override_configuration": trial_override_configuration,
                    "unit_quantity": unit_quantity,
                },
                subscription_provision_params.SubscriptionProvisionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=SubscriptionProvisionResponse,
        )

    async def transfer(
        self,
        id: str,
        *,
        destination_resource_id: str,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Subscription:
        """Transfers a subscription to a different resource ID.

        Used for multi-resource
        products where subscriptions apply to specific entities like websites or apps.

        Args:
          destination_resource_id: Resource ID to transfer the subscription to

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "X-ACCOUNT-ID": x_account_id,
                    "X-ENVIRONMENT-ID": x_environment_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/api/v1/subscriptions/{id}/transfer", id=id),
            body=await async_maybe_transform(
                {"destination_resource_id": destination_resource_id},
                subscription_transfer_params.SubscriptionTransferParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Subscription,
        )


class SubscriptionsResourceWithRawResponse:
    def __init__(self, subscriptions: SubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.retrieve = to_raw_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = to_raw_response_wrapper(
            subscriptions.update,
        )
        self.list = to_raw_response_wrapper(
            subscriptions.list,
        )
        self.cancel = to_raw_response_wrapper(
            subscriptions.cancel,
        )
        self.delegate = to_raw_response_wrapper(
            subscriptions.delegate,
        )
        self.import_ = to_raw_response_wrapper(
            subscriptions.import_,
        )
        self.migrate = to_raw_response_wrapper(
            subscriptions.migrate,
        )
        self.preview = to_raw_response_wrapper(
            subscriptions.preview,
        )
        self.provision = to_raw_response_wrapper(
            subscriptions.provision,
        )
        self.transfer = to_raw_response_wrapper(
            subscriptions.transfer,
        )

    @cached_property
    def future_update(self) -> FutureUpdateResourceWithRawResponse:
        """Operations related to subscriptions"""
        return FutureUpdateResourceWithRawResponse(self._subscriptions.future_update)

    @cached_property
    def usage(self) -> UsageResourceWithRawResponse:
        """Operations related to subscriptions"""
        return UsageResourceWithRawResponse(self._subscriptions.usage)

    @cached_property
    def invoice(self) -> InvoiceResourceWithRawResponse:
        """Operations related to subscriptions"""
        return InvoiceResourceWithRawResponse(self._subscriptions.invoice)


class AsyncSubscriptionsResourceWithRawResponse:
    def __init__(self, subscriptions: AsyncSubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.retrieve = async_to_raw_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            subscriptions.update,
        )
        self.list = async_to_raw_response_wrapper(
            subscriptions.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            subscriptions.cancel,
        )
        self.delegate = async_to_raw_response_wrapper(
            subscriptions.delegate,
        )
        self.import_ = async_to_raw_response_wrapper(
            subscriptions.import_,
        )
        self.migrate = async_to_raw_response_wrapper(
            subscriptions.migrate,
        )
        self.preview = async_to_raw_response_wrapper(
            subscriptions.preview,
        )
        self.provision = async_to_raw_response_wrapper(
            subscriptions.provision,
        )
        self.transfer = async_to_raw_response_wrapper(
            subscriptions.transfer,
        )

    @cached_property
    def future_update(self) -> AsyncFutureUpdateResourceWithRawResponse:
        """Operations related to subscriptions"""
        return AsyncFutureUpdateResourceWithRawResponse(self._subscriptions.future_update)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithRawResponse:
        """Operations related to subscriptions"""
        return AsyncUsageResourceWithRawResponse(self._subscriptions.usage)

    @cached_property
    def invoice(self) -> AsyncInvoiceResourceWithRawResponse:
        """Operations related to subscriptions"""
        return AsyncInvoiceResourceWithRawResponse(self._subscriptions.invoice)


class SubscriptionsResourceWithStreamingResponse:
    def __init__(self, subscriptions: SubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.retrieve = to_streamed_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            subscriptions.update,
        )
        self.list = to_streamed_response_wrapper(
            subscriptions.list,
        )
        self.cancel = to_streamed_response_wrapper(
            subscriptions.cancel,
        )
        self.delegate = to_streamed_response_wrapper(
            subscriptions.delegate,
        )
        self.import_ = to_streamed_response_wrapper(
            subscriptions.import_,
        )
        self.migrate = to_streamed_response_wrapper(
            subscriptions.migrate,
        )
        self.preview = to_streamed_response_wrapper(
            subscriptions.preview,
        )
        self.provision = to_streamed_response_wrapper(
            subscriptions.provision,
        )
        self.transfer = to_streamed_response_wrapper(
            subscriptions.transfer,
        )

    @cached_property
    def future_update(self) -> FutureUpdateResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return FutureUpdateResourceWithStreamingResponse(self._subscriptions.future_update)

    @cached_property
    def usage(self) -> UsageResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return UsageResourceWithStreamingResponse(self._subscriptions.usage)

    @cached_property
    def invoice(self) -> InvoiceResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return InvoiceResourceWithStreamingResponse(self._subscriptions.invoice)


class AsyncSubscriptionsResourceWithStreamingResponse:
    def __init__(self, subscriptions: AsyncSubscriptionsResource) -> None:
        self._subscriptions = subscriptions

        self.retrieve = async_to_streamed_response_wrapper(
            subscriptions.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            subscriptions.update,
        )
        self.list = async_to_streamed_response_wrapper(
            subscriptions.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            subscriptions.cancel,
        )
        self.delegate = async_to_streamed_response_wrapper(
            subscriptions.delegate,
        )
        self.import_ = async_to_streamed_response_wrapper(
            subscriptions.import_,
        )
        self.migrate = async_to_streamed_response_wrapper(
            subscriptions.migrate,
        )
        self.preview = async_to_streamed_response_wrapper(
            subscriptions.preview,
        )
        self.provision = async_to_streamed_response_wrapper(
            subscriptions.provision,
        )
        self.transfer = async_to_streamed_response_wrapper(
            subscriptions.transfer,
        )

    @cached_property
    def future_update(self) -> AsyncFutureUpdateResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return AsyncFutureUpdateResourceWithStreamingResponse(self._subscriptions.future_update)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return AsyncUsageResourceWithStreamingResponse(self._subscriptions.usage)

    @cached_property
    def invoice(self) -> AsyncInvoiceResourceWithStreamingResponse:
        """Operations related to subscriptions"""
        return AsyncInvoiceResourceWithStreamingResponse(self._subscriptions.invoice)
