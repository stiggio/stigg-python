# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ...._compat import cached_property
from ....types.v1 import (
    customer_list_params,
    customer_import_params,
    customer_update_params,
    customer_provision_params,
    customer_list_invoices_params,
    customer_list_resources_params,
    customer_check_entitlement_params,
    customer_retrieve_entitlements_params,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .integrations import (
    IntegrationsResource,
    AsyncIntegrationsResource,
    IntegrationsResourceWithRawResponse,
    AsyncIntegrationsResourceWithRawResponse,
    IntegrationsResourceWithStreamingResponse,
    AsyncIntegrationsResourceWithStreamingResponse,
)
from ....pagination import SyncMyCursorIDPage, AsyncMyCursorIDPage
from .payment_method import (
    PaymentMethodResource,
    AsyncPaymentMethodResource,
    PaymentMethodResourceWithRawResponse,
    AsyncPaymentMethodResourceWithRawResponse,
    PaymentMethodResourceWithStreamingResponse,
    AsyncPaymentMethodResourceWithStreamingResponse,
)
from ...._base_client import AsyncPaginator, make_request_options
from .entities.entities import (
    EntitiesResource,
    AsyncEntitiesResource,
    EntitiesResourceWithRawResponse,
    AsyncEntitiesResourceWithRawResponse,
    EntitiesResourceWithStreamingResponse,
    AsyncEntitiesResourceWithStreamingResponse,
)
from .promotional_entitlements import (
    PromotionalEntitlementsResource,
    AsyncPromotionalEntitlementsResource,
    PromotionalEntitlementsResourceWithRawResponse,
    AsyncPromotionalEntitlementsResourceWithRawResponse,
    PromotionalEntitlementsResourceWithStreamingResponse,
    AsyncPromotionalEntitlementsResourceWithStreamingResponse,
)
from ....types.v1.customer_response import CustomerResponse
from ....types.v1.customer_list_response import CustomerListResponse
from ....types.v1.customer_import_response import CustomerImportResponse
from ....types.v1.customer_list_invoices_response import CustomerListInvoicesResponse
from ....types.v1.customer_list_contracts_response import CustomerListContractsResponse
from ....types.v1.customer_list_resources_response import CustomerListResourcesResponse
from ....types.v1.customer_check_entitlement_response import CustomerCheckEntitlementResponse
from ....types.v1.customer_retrieve_entitlements_response import CustomerRetrieveEntitlementsResponse

__all__ = ["CustomersResource", "AsyncCustomersResource"]


class CustomersResource(SyncAPIResource):
    @cached_property
    def payment_method(self) -> PaymentMethodResource:
        """Operations related to customers"""
        return PaymentMethodResource(self._client)

    @cached_property
    def promotional_entitlements(self) -> PromotionalEntitlementsResource:
        """Operations related to promotional entitlements"""
        return PromotionalEntitlementsResource(self._client)

    @cached_property
    def integrations(self) -> IntegrationsResource:
        return IntegrationsResource(self._client)

    @cached_property
    def entities(self) -> EntitiesResource:
        return EntitiesResource(self._client)

    @cached_property
    def with_raw_response(self) -> CustomersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return CustomersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CustomersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return CustomersResourceWithStreamingResponse(self)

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
    ) -> CustomerResponse:
        """
        Retrieves a customer by their unique identifier, including billing information
        and subscription status.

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
            path_template("/api/v1/customers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerResponse,
        )

    def update(
        self,
        id: str,
        *,
        billing_currency: Optional[
            Literal[
                "usd",
                "aed",
                "all",
                "amd",
                "ang",
                "aud",
                "awg",
                "azn",
                "bam",
                "bbd",
                "bdt",
                "bgn",
                "bif",
                "bmd",
                "bnd",
                "bsd",
                "bwp",
                "byn",
                "bzd",
                "brl",
                "cad",
                "cdf",
                "chf",
                "cny",
                "czk",
                "dkk",
                "dop",
                "dzd",
                "egp",
                "etb",
                "eur",
                "fjd",
                "gbp",
                "gel",
                "gip",
                "gmd",
                "gyd",
                "hkd",
                "hrk",
                "htg",
                "idr",
                "ils",
                "inr",
                "isk",
                "jmd",
                "jpy",
                "kes",
                "kgs",
                "khr",
                "kmf",
                "krw",
                "kyd",
                "kzt",
                "lbp",
                "lkr",
                "lrd",
                "lsl",
                "mad",
                "mdl",
                "mga",
                "mkd",
                "mmk",
                "mnt",
                "mop",
                "mro",
                "mvr",
                "mwk",
                "mxn",
                "myr",
                "mzn",
                "nad",
                "ngn",
                "nok",
                "npr",
                "nzd",
                "pgk",
                "php",
                "pkr",
                "pln",
                "qar",
                "ron",
                "rsd",
                "rub",
                "rwf",
                "sar",
                "sbd",
                "scr",
                "sek",
                "sgd",
                "sle",
                "sll",
                "sos",
                "szl",
                "thb",
                "tjs",
                "top",
                "try",
                "ttd",
                "tzs",
                "uah",
                "uzs",
                "vnd",
                "vuv",
                "wst",
                "xaf",
                "xcd",
                "yer",
                "zar",
                "zmw",
                "clp",
                "djf",
                "gnf",
                "ugx",
                "pyg",
                "xof",
                "xpf",
            ]
        ]
        | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        coupon_id: Union[str, Literal[""], None] | Omit = omit,
        email: Optional[str] | Omit = omit,
        integrations: Iterable[customer_update_params.Integration] | Omit = omit,
        language: Optional[str] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        passthrough: customer_update_params.Passthrough | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Updates an existing customer's properties such as name, email, and billing
        information.

        Args:
          billing_currency: The billing currency of the customer

          billing_id: The unique identifier for the entity in the billing provider

          coupon_id: Customer level coupon

          email: The email of the customer

          integrations: List of integrations

          language: Language to use for this customer

          metadata: Custom key-value metadata to attach to the customer. When creating a customer,
              this sets the initial metadata. When updating a customer, this replaces the
              customer's existing metadata object entirely — it is not merged key by key. Omit
              this field on update to leave the customer's existing metadata untouched; pass
              an empty object to clear it.

          name: The name of the customer

          passthrough: Vendor-specific billing passthrough fields.

          salesforce_id: The unique identifier for the customer in Salesforce integration

          timezone: Timezone to use for this customer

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
            path_template("/api/v1/customers/{id}", id=id),
            body=maybe_transform(
                {
                    "billing_currency": billing_currency,
                    "billing_id": billing_id,
                    "coupon_id": coupon_id,
                    "email": email,
                    "integrations": integrations,
                    "language": language,
                    "metadata": metadata,
                    "name": name,
                    "passthrough": passthrough,
                    "salesforce_id": salesforce_id,
                    "timezone": timezone,
                },
                customer_update_params.CustomerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: customer_list_params.CreatedAt | Omit = omit,
        email: str | Omit = omit,
        limit: int | Omit = omit,
        name: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMyCursorIDPage[CustomerListResponse]:
        """
        Retrieves a paginated list of customers in the environment.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          email: Filter by exact customer email address

          limit: Maximum number of items to return

          name: Filter by exact customer name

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
            "/api/v1/customers",
            page=SyncMyCursorIDPage[CustomerListResponse],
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
                        "email": email,
                        "limit": limit,
                        "name": name,
                    },
                    customer_list_params.CustomerListParams,
                ),
            ),
            model=CustomerListResponse,
        )

    def archive(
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
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """Archives a customer, preventing new subscriptions.

        Optionally cancels existing
        subscriptions.

        Args:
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
            path_template("/api/v1/customers/{id}/archive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    def check_entitlement(
        self,
        id: str,
        *,
        currency_id: str | Omit = omit,
        dimensions: Dict[str, str] | Omit = omit,
        feature_id: str | Omit = omit,
        requested_usage: float | Omit = omit,
        requested_values: SequenceNotStr[str] | Omit = omit,
        reservation_expires_at: Union[str, datetime] | Omit = omit,
        reservation_id: str | Omit = omit,
        reservation_metadata: str | Omit = omit,
        reservation_ttl_seconds: int | Omit = omit,
        reserve_amount: float | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerCheckEntitlementResponse:
        """
        Checks a single entitlement (feature or credit) for a customer or resource.
        Supports `requestedUsage` and `requestedValues` to evaluate against limits or
        enum values. Pass `dimensions` to also check the governance budgets of the
        entities the usage is attributed to; the response then includes `chains`. Each
        call reaches the Stigg API directly, so latency reflects a network round trip.
        For entitlement checks on a hot path (e.g. gating a request in real time), the
        Stigg Node Server SDK (with its built-in cache) or the Sidecar will typically
        respond faster and keep working through brief Stigg outages; reach for this
        endpoint when a live HTTP call is the natural fit, such as from a non-Node
        backend or a server-side job.

        Args:
          currency_id: Currency ID (refId) to check for credit entitlements. Mutually exclusive with
              `featureId`.

          dimensions: Attribution map of the entities the usage is attributed to (e.g.
              `dimensions[userId]=u1`). When provided, their governance budgets are checked
              too and the response includes `chains`.

          feature_id: Feature ID (refId) to check. Mutually exclusive with `currencyId`.

          requested_usage: Requested usage amount to evaluate against the entitlement limit (numeric
              features only); negative for usage given back

          requested_values: Requested values to evaluate against allowed values (enum features only)

          reservation_expires_at: When the reservation expires (ISO 8601, at most 24 hours ahead). Mutually
              exclusive with `reservationTtlSeconds`.

          reservation_id: Client-provided reservation ID, required with `reserveAmount`. Retry with the
              same ID to get the same result; reuse with different parameters is a conflict.

          reservation_metadata: JSON-encoded object of string values to attach to the reservation.

          reservation_ttl_seconds: How long the reservation holds the credits, in seconds (1–86400, default 3600).
              Mutually exclusive with `reservationExpiresAt`.

          reserve_amount: Credits to reserve (credit entitlements only). The check is decided and the
              credits held atomically; `requestedUsage` is ignored. Not supported with
              `dimensions`.

          resource_id: Resource ID to scope the entitlement check to a specific resource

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
            path_template("/api/v1/customers/{id}/entitlements/check", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency_id": currency_id,
                        "dimensions": dimensions,
                        "feature_id": feature_id,
                        "requested_usage": requested_usage,
                        "requested_values": requested_values,
                        "reservation_expires_at": reservation_expires_at,
                        "reservation_id": reservation_id,
                        "reservation_metadata": reservation_metadata,
                        "reservation_ttl_seconds": reservation_ttl_seconds,
                        "reserve_amount": reserve_amount,
                        "resource_id": resource_id,
                    },
                    customer_check_entitlement_params.CustomerCheckEntitlementParams,
                ),
            ),
            cast_to=CustomerCheckEntitlementResponse,
        )

    def import_(
        self,
        *,
        customers: Iterable[customer_import_params.Customer],
        integration_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerImportResponse:
        """Imports multiple customers in bulk.

        Used for migrating customer data from
        external systems.

        Args:
          customers: List of customer objects to import

          integration_id: The internal ID of the integration this record is linked to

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
            "/api/v1/customers/import",
            body=maybe_transform(
                {
                    "customers": customers,
                    "integration_id": integration_id,
                },
                customer_import_params.CustomerImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerImportResponse,
        )

    def list_contracts(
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
    ) -> CustomerListContractsResponse:
        """Retrieves a customer's contracts.

        Each contract that has a billing contract is
        enriched with a preview of its upcoming (next) invoice when available. Returns
        an empty list when the customer has no contracts.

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
            path_template("/api/v1/customers/{id}/contracts", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerListContractsResponse,
        )

    def list_invoices(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        contract_external_id: str | Omit = omit,
        issued_after: Union[str, datetime] | Omit = omit,
        issued_before: Union[str, datetime] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["issueDate", "dueDate", "total"] | Omit = omit,
        order_dir: Literal["ASC", "DESC"] | Omit = omit,
        state_in: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMyCursorIDPage[CustomerListInvoicesResponse]:
        """
        Retrieves a cursor-paginated list of a customer's invoices, fetched live from
        the connected billing provider. Ordered by issue date ascending by default;
        override with orderBy (issueDate | dueDate | total) and orderDir (ASC | DESC).
        Optionally narrowed to one contract, an issue-date range, and/or a set of
        invoice states. Returns an empty list when no billing provider is connected or
        the customer is not synced.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          contract_external_id: Filter to invoices for this contract only (contract external ID or Received
              contract ID). Omit for all contracts.

          issued_after: Filter to invoices issued on or after this date, inclusive (ISO 8601)

          issued_before: Filter to invoices issued on or before this date, inclusive (ISO 8601)

          limit: Maximum number of items to return

          order_by: Field to sort by: issueDate (default), dueDate, or total

          order_dir: Sort direction: ASC (default) or DESC

          state_in: Filter by invoice state. Supports comma-separated values for multiple states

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
        return self._get_api_list(
            path_template("/api/v1/customers/{id}/invoices", id=id),
            page=SyncMyCursorIDPage[CustomerListInvoicesResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "contract_external_id": contract_external_id,
                        "issued_after": issued_after,
                        "issued_before": issued_before,
                        "limit": limit,
                        "order_by": order_by,
                        "order_dir": order_dir,
                        "state_in": state_in,
                    },
                    customer_list_invoices_params.CustomerListInvoicesParams,
                ),
            ),
            model=CustomerListInvoicesResponse,
        )

    def list_resources(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMyCursorIDPage[CustomerListResourcesResponse]:
        """
        Retrieves a paginated list of resources within the same customer.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          limit: Maximum number of items to return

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
        return self._get_api_list(
            path_template("/api/v1/customers/{id}/resources", id=id),
            page=SyncMyCursorIDPage[CustomerListResourcesResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                    },
                    customer_list_resources_params.CustomerListResourcesParams,
                ),
            ),
            model=CustomerListResourcesResponse,
        )

    def provision(
        self,
        *,
        id: str,
        billing_currency: Optional[
            Literal[
                "usd",
                "aed",
                "all",
                "amd",
                "ang",
                "aud",
                "awg",
                "azn",
                "bam",
                "bbd",
                "bdt",
                "bgn",
                "bif",
                "bmd",
                "bnd",
                "bsd",
                "bwp",
                "byn",
                "bzd",
                "brl",
                "cad",
                "cdf",
                "chf",
                "cny",
                "czk",
                "dkk",
                "dop",
                "dzd",
                "egp",
                "etb",
                "eur",
                "fjd",
                "gbp",
                "gel",
                "gip",
                "gmd",
                "gyd",
                "hkd",
                "hrk",
                "htg",
                "idr",
                "ils",
                "inr",
                "isk",
                "jmd",
                "jpy",
                "kes",
                "kgs",
                "khr",
                "kmf",
                "krw",
                "kyd",
                "kzt",
                "lbp",
                "lkr",
                "lrd",
                "lsl",
                "mad",
                "mdl",
                "mga",
                "mkd",
                "mmk",
                "mnt",
                "mop",
                "mro",
                "mvr",
                "mwk",
                "mxn",
                "myr",
                "mzn",
                "nad",
                "ngn",
                "nok",
                "npr",
                "nzd",
                "pgk",
                "php",
                "pkr",
                "pln",
                "qar",
                "ron",
                "rsd",
                "rub",
                "rwf",
                "sar",
                "sbd",
                "scr",
                "sek",
                "sgd",
                "sle",
                "sll",
                "sos",
                "szl",
                "thb",
                "tjs",
                "top",
                "try",
                "ttd",
                "tzs",
                "uah",
                "uzs",
                "vnd",
                "vuv",
                "wst",
                "xaf",
                "xcd",
                "yer",
                "zar",
                "zmw",
                "clp",
                "djf",
                "gnf",
                "ugx",
                "pyg",
                "xof",
                "xpf",
            ]
        ]
        | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        coupon_id: Union[str, Literal[""], None] | Omit = omit,
        default_payment_method: Optional[customer_provision_params.DefaultPaymentMethod] | Omit = omit,
        email: Optional[str] | Omit = omit,
        integrations: Iterable[customer_provision_params.Integration] | Omit = omit,
        language: Optional[str] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        passthrough: customer_provision_params.Passthrough | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Creates a new customer.

        Args:
          id: Customer slug

          billing_currency: The billing currency of the customer

          billing_id: The unique identifier for the entity in the billing provider

          coupon_id: Customer level coupon

          default_payment_method: The default payment method details

          email: The email of the customer

          integrations: List of integrations

          language: Language to use for this customer

          metadata: Custom key-value metadata to attach to the customer. When creating a customer,
              this sets the initial metadata. When updating a customer, this replaces the
              customer's existing metadata object entirely — it is not merged key by key. Omit
              this field on update to leave the customer's existing metadata untouched; pass
              an empty object to clear it.

          name: The name of the customer

          passthrough: Vendor-specific billing passthrough fields.

          salesforce_id: The unique identifier for the customer in Salesforce integration

          timezone: Timezone to use for this customer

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
            "/api/v1/customers",
            body=maybe_transform(
                {
                    "id": id,
                    "billing_currency": billing_currency,
                    "billing_id": billing_id,
                    "coupon_id": coupon_id,
                    "default_payment_method": default_payment_method,
                    "email": email,
                    "integrations": integrations,
                    "language": language,
                    "metadata": metadata,
                    "name": name,
                    "passthrough": passthrough,
                    "salesforce_id": salesforce_id,
                    "timezone": timezone,
                },
                customer_provision_params.CustomerProvisionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    def retrieve_entitlements(
        self,
        id: str,
        *,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerRetrieveEntitlementsResponse:
        """
        Retrieves the effective entitlements for a customer or resource, including
        feature and credit entitlements. Each call reaches the Stigg API directly, so
        latency reflects a network round trip. For entitlement checks on a hot path
        (e.g. gating a request in real time), the Stigg Node Server SDK (with its
        built-in cache) or the Sidecar will typically respond faster and keep working
        through brief Stigg outages; reach for this endpoint when a live HTTP call is
        the natural fit, such as from a non-Node backend or a server-side job.

        Args:
          resource_id: Resource ID to scope entitlements to a specific resource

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
            path_template("/api/v1/customers/{id}/entitlements", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"resource_id": resource_id},
                    customer_retrieve_entitlements_params.CustomerRetrieveEntitlementsParams,
                ),
            ),
            cast_to=CustomerRetrieveEntitlementsResponse,
        )

    def unarchive(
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
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Restores an archived customer, allowing them to create new subscriptions again.

        Args:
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
            path_template("/api/v1/customers/{id}/unarchive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )


class AsyncCustomersResource(AsyncAPIResource):
    @cached_property
    def payment_method(self) -> AsyncPaymentMethodResource:
        """Operations related to customers"""
        return AsyncPaymentMethodResource(self._client)

    @cached_property
    def promotional_entitlements(self) -> AsyncPromotionalEntitlementsResource:
        """Operations related to promotional entitlements"""
        return AsyncPromotionalEntitlementsResource(self._client)

    @cached_property
    def integrations(self) -> AsyncIntegrationsResource:
        return AsyncIntegrationsResource(self._client)

    @cached_property
    def entities(self) -> AsyncEntitiesResource:
        return AsyncEntitiesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncCustomersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCustomersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCustomersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncCustomersResourceWithStreamingResponse(self)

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
    ) -> CustomerResponse:
        """
        Retrieves a customer by their unique identifier, including billing information
        and subscription status.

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
            path_template("/api/v1/customers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerResponse,
        )

    async def update(
        self,
        id: str,
        *,
        billing_currency: Optional[
            Literal[
                "usd",
                "aed",
                "all",
                "amd",
                "ang",
                "aud",
                "awg",
                "azn",
                "bam",
                "bbd",
                "bdt",
                "bgn",
                "bif",
                "bmd",
                "bnd",
                "bsd",
                "bwp",
                "byn",
                "bzd",
                "brl",
                "cad",
                "cdf",
                "chf",
                "cny",
                "czk",
                "dkk",
                "dop",
                "dzd",
                "egp",
                "etb",
                "eur",
                "fjd",
                "gbp",
                "gel",
                "gip",
                "gmd",
                "gyd",
                "hkd",
                "hrk",
                "htg",
                "idr",
                "ils",
                "inr",
                "isk",
                "jmd",
                "jpy",
                "kes",
                "kgs",
                "khr",
                "kmf",
                "krw",
                "kyd",
                "kzt",
                "lbp",
                "lkr",
                "lrd",
                "lsl",
                "mad",
                "mdl",
                "mga",
                "mkd",
                "mmk",
                "mnt",
                "mop",
                "mro",
                "mvr",
                "mwk",
                "mxn",
                "myr",
                "mzn",
                "nad",
                "ngn",
                "nok",
                "npr",
                "nzd",
                "pgk",
                "php",
                "pkr",
                "pln",
                "qar",
                "ron",
                "rsd",
                "rub",
                "rwf",
                "sar",
                "sbd",
                "scr",
                "sek",
                "sgd",
                "sle",
                "sll",
                "sos",
                "szl",
                "thb",
                "tjs",
                "top",
                "try",
                "ttd",
                "tzs",
                "uah",
                "uzs",
                "vnd",
                "vuv",
                "wst",
                "xaf",
                "xcd",
                "yer",
                "zar",
                "zmw",
                "clp",
                "djf",
                "gnf",
                "ugx",
                "pyg",
                "xof",
                "xpf",
            ]
        ]
        | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        coupon_id: Union[str, Literal[""], None] | Omit = omit,
        email: Optional[str] | Omit = omit,
        integrations: Iterable[customer_update_params.Integration] | Omit = omit,
        language: Optional[str] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        passthrough: customer_update_params.Passthrough | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Updates an existing customer's properties such as name, email, and billing
        information.

        Args:
          billing_currency: The billing currency of the customer

          billing_id: The unique identifier for the entity in the billing provider

          coupon_id: Customer level coupon

          email: The email of the customer

          integrations: List of integrations

          language: Language to use for this customer

          metadata: Custom key-value metadata to attach to the customer. When creating a customer,
              this sets the initial metadata. When updating a customer, this replaces the
              customer's existing metadata object entirely — it is not merged key by key. Omit
              this field on update to leave the customer's existing metadata untouched; pass
              an empty object to clear it.

          name: The name of the customer

          passthrough: Vendor-specific billing passthrough fields.

          salesforce_id: The unique identifier for the customer in Salesforce integration

          timezone: Timezone to use for this customer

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
            path_template("/api/v1/customers/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "billing_currency": billing_currency,
                    "billing_id": billing_id,
                    "coupon_id": coupon_id,
                    "email": email,
                    "integrations": integrations,
                    "language": language,
                    "metadata": metadata,
                    "name": name,
                    "passthrough": passthrough,
                    "salesforce_id": salesforce_id,
                    "timezone": timezone,
                },
                customer_update_params.CustomerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: customer_list_params.CreatedAt | Omit = omit,
        email: str | Omit = omit,
        limit: int | Omit = omit,
        name: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[CustomerListResponse, AsyncMyCursorIDPage[CustomerListResponse]]:
        """
        Retrieves a paginated list of customers in the environment.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          email: Filter by exact customer email address

          limit: Maximum number of items to return

          name: Filter by exact customer name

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
            "/api/v1/customers",
            page=AsyncMyCursorIDPage[CustomerListResponse],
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
                        "email": email,
                        "limit": limit,
                        "name": name,
                    },
                    customer_list_params.CustomerListParams,
                ),
            ),
            model=CustomerListResponse,
        )

    async def archive(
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
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """Archives a customer, preventing new subscriptions.

        Optionally cancels existing
        subscriptions.

        Args:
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
            path_template("/api/v1/customers/{id}/archive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    async def check_entitlement(
        self,
        id: str,
        *,
        currency_id: str | Omit = omit,
        dimensions: Dict[str, str] | Omit = omit,
        feature_id: str | Omit = omit,
        requested_usage: float | Omit = omit,
        requested_values: SequenceNotStr[str] | Omit = omit,
        reservation_expires_at: Union[str, datetime] | Omit = omit,
        reservation_id: str | Omit = omit,
        reservation_metadata: str | Omit = omit,
        reservation_ttl_seconds: int | Omit = omit,
        reserve_amount: float | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerCheckEntitlementResponse:
        """
        Checks a single entitlement (feature or credit) for a customer or resource.
        Supports `requestedUsage` and `requestedValues` to evaluate against limits or
        enum values. Pass `dimensions` to also check the governance budgets of the
        entities the usage is attributed to; the response then includes `chains`. Each
        call reaches the Stigg API directly, so latency reflects a network round trip.
        For entitlement checks on a hot path (e.g. gating a request in real time), the
        Stigg Node Server SDK (with its built-in cache) or the Sidecar will typically
        respond faster and keep working through brief Stigg outages; reach for this
        endpoint when a live HTTP call is the natural fit, such as from a non-Node
        backend or a server-side job.

        Args:
          currency_id: Currency ID (refId) to check for credit entitlements. Mutually exclusive with
              `featureId`.

          dimensions: Attribution map of the entities the usage is attributed to (e.g.
              `dimensions[userId]=u1`). When provided, their governance budgets are checked
              too and the response includes `chains`.

          feature_id: Feature ID (refId) to check. Mutually exclusive with `currencyId`.

          requested_usage: Requested usage amount to evaluate against the entitlement limit (numeric
              features only); negative for usage given back

          requested_values: Requested values to evaluate against allowed values (enum features only)

          reservation_expires_at: When the reservation expires (ISO 8601, at most 24 hours ahead). Mutually
              exclusive with `reservationTtlSeconds`.

          reservation_id: Client-provided reservation ID, required with `reserveAmount`. Retry with the
              same ID to get the same result; reuse with different parameters is a conflict.

          reservation_metadata: JSON-encoded object of string values to attach to the reservation.

          reservation_ttl_seconds: How long the reservation holds the credits, in seconds (1–86400, default 3600).
              Mutually exclusive with `reservationExpiresAt`.

          reserve_amount: Credits to reserve (credit entitlements only). The check is decided and the
              credits held atomically; `requestedUsage` is ignored. Not supported with
              `dimensions`.

          resource_id: Resource ID to scope the entitlement check to a specific resource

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
            path_template("/api/v1/customers/{id}/entitlements/check", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "currency_id": currency_id,
                        "dimensions": dimensions,
                        "feature_id": feature_id,
                        "requested_usage": requested_usage,
                        "requested_values": requested_values,
                        "reservation_expires_at": reservation_expires_at,
                        "reservation_id": reservation_id,
                        "reservation_metadata": reservation_metadata,
                        "reservation_ttl_seconds": reservation_ttl_seconds,
                        "reserve_amount": reserve_amount,
                        "resource_id": resource_id,
                    },
                    customer_check_entitlement_params.CustomerCheckEntitlementParams,
                ),
            ),
            cast_to=CustomerCheckEntitlementResponse,
        )

    async def import_(
        self,
        *,
        customers: Iterable[customer_import_params.Customer],
        integration_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerImportResponse:
        """Imports multiple customers in bulk.

        Used for migrating customer data from
        external systems.

        Args:
          customers: List of customer objects to import

          integration_id: The internal ID of the integration this record is linked to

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
            "/api/v1/customers/import",
            body=await async_maybe_transform(
                {
                    "customers": customers,
                    "integration_id": integration_id,
                },
                customer_import_params.CustomerImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerImportResponse,
        )

    async def list_contracts(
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
    ) -> CustomerListContractsResponse:
        """Retrieves a customer's contracts.

        Each contract that has a billing contract is
        enriched with a preview of its upcoming (next) invoice when available. Returns
        an empty list when the customer has no contracts.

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
            path_template("/api/v1/customers/{id}/contracts", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomerListContractsResponse,
        )

    def list_invoices(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        contract_external_id: str | Omit = omit,
        issued_after: Union[str, datetime] | Omit = omit,
        issued_before: Union[str, datetime] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["issueDate", "dueDate", "total"] | Omit = omit,
        order_dir: Literal["ASC", "DESC"] | Omit = omit,
        state_in: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[CustomerListInvoicesResponse, AsyncMyCursorIDPage[CustomerListInvoicesResponse]]:
        """
        Retrieves a cursor-paginated list of a customer's invoices, fetched live from
        the connected billing provider. Ordered by issue date ascending by default;
        override with orderBy (issueDate | dueDate | total) and orderDir (ASC | DESC).
        Optionally narrowed to one contract, an issue-date range, and/or a set of
        invoice states. Returns an empty list when no billing provider is connected or
        the customer is not synced.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          contract_external_id: Filter to invoices for this contract only (contract external ID or Received
              contract ID). Omit for all contracts.

          issued_after: Filter to invoices issued on or after this date, inclusive (ISO 8601)

          issued_before: Filter to invoices issued on or before this date, inclusive (ISO 8601)

          limit: Maximum number of items to return

          order_by: Field to sort by: issueDate (default), dueDate, or total

          order_dir: Sort direction: ASC (default) or DESC

          state_in: Filter by invoice state. Supports comma-separated values for multiple states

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
        return self._get_api_list(
            path_template("/api/v1/customers/{id}/invoices", id=id),
            page=AsyncMyCursorIDPage[CustomerListInvoicesResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "contract_external_id": contract_external_id,
                        "issued_after": issued_after,
                        "issued_before": issued_before,
                        "limit": limit,
                        "order_by": order_by,
                        "order_dir": order_dir,
                        "state_in": state_in,
                    },
                    customer_list_invoices_params.CustomerListInvoicesParams,
                ),
            ),
            model=CustomerListInvoicesResponse,
        )

    def list_resources(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[CustomerListResourcesResponse, AsyncMyCursorIDPage[CustomerListResourcesResponse]]:
        """
        Retrieves a paginated list of resources within the same customer.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          limit: Maximum number of items to return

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
        return self._get_api_list(
            path_template("/api/v1/customers/{id}/resources", id=id),
            page=AsyncMyCursorIDPage[CustomerListResourcesResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                    },
                    customer_list_resources_params.CustomerListResourcesParams,
                ),
            ),
            model=CustomerListResourcesResponse,
        )

    async def provision(
        self,
        *,
        id: str,
        billing_currency: Optional[
            Literal[
                "usd",
                "aed",
                "all",
                "amd",
                "ang",
                "aud",
                "awg",
                "azn",
                "bam",
                "bbd",
                "bdt",
                "bgn",
                "bif",
                "bmd",
                "bnd",
                "bsd",
                "bwp",
                "byn",
                "bzd",
                "brl",
                "cad",
                "cdf",
                "chf",
                "cny",
                "czk",
                "dkk",
                "dop",
                "dzd",
                "egp",
                "etb",
                "eur",
                "fjd",
                "gbp",
                "gel",
                "gip",
                "gmd",
                "gyd",
                "hkd",
                "hrk",
                "htg",
                "idr",
                "ils",
                "inr",
                "isk",
                "jmd",
                "jpy",
                "kes",
                "kgs",
                "khr",
                "kmf",
                "krw",
                "kyd",
                "kzt",
                "lbp",
                "lkr",
                "lrd",
                "lsl",
                "mad",
                "mdl",
                "mga",
                "mkd",
                "mmk",
                "mnt",
                "mop",
                "mro",
                "mvr",
                "mwk",
                "mxn",
                "myr",
                "mzn",
                "nad",
                "ngn",
                "nok",
                "npr",
                "nzd",
                "pgk",
                "php",
                "pkr",
                "pln",
                "qar",
                "ron",
                "rsd",
                "rub",
                "rwf",
                "sar",
                "sbd",
                "scr",
                "sek",
                "sgd",
                "sle",
                "sll",
                "sos",
                "szl",
                "thb",
                "tjs",
                "top",
                "try",
                "ttd",
                "tzs",
                "uah",
                "uzs",
                "vnd",
                "vuv",
                "wst",
                "xaf",
                "xcd",
                "yer",
                "zar",
                "zmw",
                "clp",
                "djf",
                "gnf",
                "ugx",
                "pyg",
                "xof",
                "xpf",
            ]
        ]
        | Omit = omit,
        billing_id: Optional[str] | Omit = omit,
        coupon_id: Union[str, Literal[""], None] | Omit = omit,
        default_payment_method: Optional[customer_provision_params.DefaultPaymentMethod] | Omit = omit,
        email: Optional[str] | Omit = omit,
        integrations: Iterable[customer_provision_params.Integration] | Omit = omit,
        language: Optional[str] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        passthrough: customer_provision_params.Passthrough | Omit = omit,
        salesforce_id: Optional[str] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Creates a new customer.

        Args:
          id: Customer slug

          billing_currency: The billing currency of the customer

          billing_id: The unique identifier for the entity in the billing provider

          coupon_id: Customer level coupon

          default_payment_method: The default payment method details

          email: The email of the customer

          integrations: List of integrations

          language: Language to use for this customer

          metadata: Custom key-value metadata to attach to the customer. When creating a customer,
              this sets the initial metadata. When updating a customer, this replaces the
              customer's existing metadata object entirely — it is not merged key by key. Omit
              this field on update to leave the customer's existing metadata untouched; pass
              an empty object to clear it.

          name: The name of the customer

          passthrough: Vendor-specific billing passthrough fields.

          salesforce_id: The unique identifier for the customer in Salesforce integration

          timezone: Timezone to use for this customer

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
            "/api/v1/customers",
            body=await async_maybe_transform(
                {
                    "id": id,
                    "billing_currency": billing_currency,
                    "billing_id": billing_id,
                    "coupon_id": coupon_id,
                    "default_payment_method": default_payment_method,
                    "email": email,
                    "integrations": integrations,
                    "language": language,
                    "metadata": metadata,
                    "name": name,
                    "passthrough": passthrough,
                    "salesforce_id": salesforce_id,
                    "timezone": timezone,
                },
                customer_provision_params.CustomerProvisionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )

    async def retrieve_entitlements(
        self,
        id: str,
        *,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomerRetrieveEntitlementsResponse:
        """
        Retrieves the effective entitlements for a customer or resource, including
        feature and credit entitlements. Each call reaches the Stigg API directly, so
        latency reflects a network round trip. For entitlement checks on a hot path
        (e.g. gating a request in real time), the Stigg Node Server SDK (with its
        built-in cache) or the Sidecar will typically respond faster and keep working
        through brief Stigg outages; reach for this endpoint when a live HTTP call is
        the natural fit, such as from a non-Node backend or a server-side job.

        Args:
          resource_id: Resource ID to scope entitlements to a specific resource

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
            path_template("/api/v1/customers/{id}/entitlements", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"resource_id": resource_id},
                    customer_retrieve_entitlements_params.CustomerRetrieveEntitlementsParams,
                ),
            ),
            cast_to=CustomerRetrieveEntitlementsResponse,
        )

    async def unarchive(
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
        idempotency_key: str | None = None,
    ) -> CustomerResponse:
        """
        Restores an archived customer, allowing them to create new subscriptions again.

        Args:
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
            path_template("/api/v1/customers/{id}/unarchive", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CustomerResponse,
        )


class CustomersResourceWithRawResponse:
    def __init__(self, customers: CustomersResource) -> None:
        self._customers = customers

        self.retrieve = to_raw_response_wrapper(
            customers.retrieve,
        )
        self.update = to_raw_response_wrapper(
            customers.update,
        )
        self.list = to_raw_response_wrapper(
            customers.list,
        )
        self.archive = to_raw_response_wrapper(
            customers.archive,
        )
        self.check_entitlement = to_raw_response_wrapper(
            customers.check_entitlement,
        )
        self.import_ = to_raw_response_wrapper(
            customers.import_,
        )
        self.list_contracts = to_raw_response_wrapper(
            customers.list_contracts,
        )
        self.list_invoices = to_raw_response_wrapper(
            customers.list_invoices,
        )
        self.list_resources = to_raw_response_wrapper(
            customers.list_resources,
        )
        self.provision = to_raw_response_wrapper(
            customers.provision,
        )
        self.retrieve_entitlements = to_raw_response_wrapper(
            customers.retrieve_entitlements,
        )
        self.unarchive = to_raw_response_wrapper(
            customers.unarchive,
        )

    @cached_property
    def payment_method(self) -> PaymentMethodResourceWithRawResponse:
        """Operations related to customers"""
        return PaymentMethodResourceWithRawResponse(self._customers.payment_method)

    @cached_property
    def promotional_entitlements(self) -> PromotionalEntitlementsResourceWithRawResponse:
        """Operations related to promotional entitlements"""
        return PromotionalEntitlementsResourceWithRawResponse(self._customers.promotional_entitlements)

    @cached_property
    def integrations(self) -> IntegrationsResourceWithRawResponse:
        return IntegrationsResourceWithRawResponse(self._customers.integrations)

    @cached_property
    def entities(self) -> EntitiesResourceWithRawResponse:
        return EntitiesResourceWithRawResponse(self._customers.entities)


class AsyncCustomersResourceWithRawResponse:
    def __init__(self, customers: AsyncCustomersResource) -> None:
        self._customers = customers

        self.retrieve = async_to_raw_response_wrapper(
            customers.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            customers.update,
        )
        self.list = async_to_raw_response_wrapper(
            customers.list,
        )
        self.archive = async_to_raw_response_wrapper(
            customers.archive,
        )
        self.check_entitlement = async_to_raw_response_wrapper(
            customers.check_entitlement,
        )
        self.import_ = async_to_raw_response_wrapper(
            customers.import_,
        )
        self.list_contracts = async_to_raw_response_wrapper(
            customers.list_contracts,
        )
        self.list_invoices = async_to_raw_response_wrapper(
            customers.list_invoices,
        )
        self.list_resources = async_to_raw_response_wrapper(
            customers.list_resources,
        )
        self.provision = async_to_raw_response_wrapper(
            customers.provision,
        )
        self.retrieve_entitlements = async_to_raw_response_wrapper(
            customers.retrieve_entitlements,
        )
        self.unarchive = async_to_raw_response_wrapper(
            customers.unarchive,
        )

    @cached_property
    def payment_method(self) -> AsyncPaymentMethodResourceWithRawResponse:
        """Operations related to customers"""
        return AsyncPaymentMethodResourceWithRawResponse(self._customers.payment_method)

    @cached_property
    def promotional_entitlements(self) -> AsyncPromotionalEntitlementsResourceWithRawResponse:
        """Operations related to promotional entitlements"""
        return AsyncPromotionalEntitlementsResourceWithRawResponse(self._customers.promotional_entitlements)

    @cached_property
    def integrations(self) -> AsyncIntegrationsResourceWithRawResponse:
        return AsyncIntegrationsResourceWithRawResponse(self._customers.integrations)

    @cached_property
    def entities(self) -> AsyncEntitiesResourceWithRawResponse:
        return AsyncEntitiesResourceWithRawResponse(self._customers.entities)


class CustomersResourceWithStreamingResponse:
    def __init__(self, customers: CustomersResource) -> None:
        self._customers = customers

        self.retrieve = to_streamed_response_wrapper(
            customers.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            customers.update,
        )
        self.list = to_streamed_response_wrapper(
            customers.list,
        )
        self.archive = to_streamed_response_wrapper(
            customers.archive,
        )
        self.check_entitlement = to_streamed_response_wrapper(
            customers.check_entitlement,
        )
        self.import_ = to_streamed_response_wrapper(
            customers.import_,
        )
        self.list_contracts = to_streamed_response_wrapper(
            customers.list_contracts,
        )
        self.list_invoices = to_streamed_response_wrapper(
            customers.list_invoices,
        )
        self.list_resources = to_streamed_response_wrapper(
            customers.list_resources,
        )
        self.provision = to_streamed_response_wrapper(
            customers.provision,
        )
        self.retrieve_entitlements = to_streamed_response_wrapper(
            customers.retrieve_entitlements,
        )
        self.unarchive = to_streamed_response_wrapper(
            customers.unarchive,
        )

    @cached_property
    def payment_method(self) -> PaymentMethodResourceWithStreamingResponse:
        """Operations related to customers"""
        return PaymentMethodResourceWithStreamingResponse(self._customers.payment_method)

    @cached_property
    def promotional_entitlements(self) -> PromotionalEntitlementsResourceWithStreamingResponse:
        """Operations related to promotional entitlements"""
        return PromotionalEntitlementsResourceWithStreamingResponse(self._customers.promotional_entitlements)

    @cached_property
    def integrations(self) -> IntegrationsResourceWithStreamingResponse:
        return IntegrationsResourceWithStreamingResponse(self._customers.integrations)

    @cached_property
    def entities(self) -> EntitiesResourceWithStreamingResponse:
        return EntitiesResourceWithStreamingResponse(self._customers.entities)


class AsyncCustomersResourceWithStreamingResponse:
    def __init__(self, customers: AsyncCustomersResource) -> None:
        self._customers = customers

        self.retrieve = async_to_streamed_response_wrapper(
            customers.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            customers.update,
        )
        self.list = async_to_streamed_response_wrapper(
            customers.list,
        )
        self.archive = async_to_streamed_response_wrapper(
            customers.archive,
        )
        self.check_entitlement = async_to_streamed_response_wrapper(
            customers.check_entitlement,
        )
        self.import_ = async_to_streamed_response_wrapper(
            customers.import_,
        )
        self.list_contracts = async_to_streamed_response_wrapper(
            customers.list_contracts,
        )
        self.list_invoices = async_to_streamed_response_wrapper(
            customers.list_invoices,
        )
        self.list_resources = async_to_streamed_response_wrapper(
            customers.list_resources,
        )
        self.provision = async_to_streamed_response_wrapper(
            customers.provision,
        )
        self.retrieve_entitlements = async_to_streamed_response_wrapper(
            customers.retrieve_entitlements,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            customers.unarchive,
        )

    @cached_property
    def payment_method(self) -> AsyncPaymentMethodResourceWithStreamingResponse:
        """Operations related to customers"""
        return AsyncPaymentMethodResourceWithStreamingResponse(self._customers.payment_method)

    @cached_property
    def promotional_entitlements(self) -> AsyncPromotionalEntitlementsResourceWithStreamingResponse:
        """Operations related to promotional entitlements"""
        return AsyncPromotionalEntitlementsResourceWithStreamingResponse(self._customers.promotional_entitlements)

    @cached_property
    def integrations(self) -> AsyncIntegrationsResourceWithStreamingResponse:
        return AsyncIntegrationsResourceWithStreamingResponse(self._customers.integrations)

    @cached_property
    def entities(self) -> AsyncEntitiesResourceWithStreamingResponse:
        return AsyncEntitiesResourceWithStreamingResponse(self._customers.entities)
