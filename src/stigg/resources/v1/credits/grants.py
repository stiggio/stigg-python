# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncMyCursorIDPage, AsyncMyCursorIDPage
from ...._base_client import AsyncPaginator, make_request_options
from ....types.v1.credits import grant_list_params, grant_create_params
from ....types.v1.credits.grant_list_response import GrantListResponse
from ....types.v1.credits.credit_grant_response import CreditGrantResponse

__all__ = ["GrantsResource", "AsyncGrantsResource"]


class GrantsResource(SyncAPIResource):
    """Operations related to credit grants"""

    @cached_property
    def with_raw_response(self) -> GrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return GrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return GrantsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        amount: float,
        currency_id: str,
        customer_id: str,
        display_name: str,
        grant_type: Literal["PAID", "PROMOTIONAL"],
        await_payment_confirmation: bool | Omit = omit,
        billing_information: grant_create_params.BillingInformation | Omit = omit,
        comment: str | Omit = omit,
        cost: grant_create_params.Cost | Omit = omit,
        effective_at: Union[str, datetime] | Omit = omit,
        expire_at: Union[str, datetime] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        payment_collection_method: Literal["CHARGE", "INVOICE", "NONE"] | Omit = omit,
        priority: int | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CreditGrantResponse:
        """
        Creates a new credit grant for a customer with specified amount, type, and
        optional billing configuration.

        Args:
          amount: The credit amount to grant

          currency_id: The credit currency ID (required)

          customer_id: The customer ID to grant credits to (required)

          display_name: The display name for the credit grant

          grant_type: The type of credit grant (PAID, PROMOTIONAL)

          await_payment_confirmation: Whether to wait for payment confirmation before returning (default: true). When
              false, the request returns immediately while payment (if any) is collected
              asynchronously; check the returned status to see whether the credits are already
              usable.

          billing_information: Billing information for the credit grant, used when the grant has a payment
              collection method that requires collecting payment (e.g. invoice due date,
              billing address).

          comment: An optional comment on the credit grant

          cost: The monetary cost of the credit grant

          effective_at: The date when the credit grant becomes effective

          expire_at: The date when the credit grant expires

          metadata: Additional metadata for the credit grant

          payment_collection_method: The payment collection method (CHARGE, INVOICE, NONE). Optional if the grant has
              no `cost`, since there is nothing to collect payment for. With NONE or CHARGE,
              the grant is active and its credits are usable right away (or as soon as the
              charge succeeds). With INVOICE, the grant stays pending — its credits are not
              usable — until the generated invoice is paid.

          priority: Determines which grant is drawn down first when the customer has multiple active
              grants in the same currency (0-100). Lower numbers are consumed first. Defaults
              to 50 — the same default used for recurring credits granted by a plan or price —
              so without setting this explicitly, draw order against plan-included credits
              falls back to expiration date and grant type. To have this grant consumed before
              or after plan-included credits, set a lower or higher priority than the
              plan/price credit configuration.

          resource_id: The resource ID to scope the grant to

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
            "/api/v1/credits/grants",
            body=maybe_transform(
                {
                    "amount": amount,
                    "currency_id": currency_id,
                    "customer_id": customer_id,
                    "display_name": display_name,
                    "grant_type": grant_type,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_information": billing_information,
                    "comment": comment,
                    "cost": cost,
                    "effective_at": effective_at,
                    "expire_at": expire_at,
                    "metadata": metadata,
                    "payment_collection_method": payment_collection_method,
                    "priority": priority,
                    "resource_id": resource_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CreditGrantResponse,
        )

    def list(
        self,
        *,
        customer_id: str,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: grant_list_params.CreatedAt | Omit = omit,
        currency_id: str | Omit = omit,
        limit: int | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMyCursorIDPage[GrantListResponse]:
        """
        Retrieves a paginated list of credit grants for a customer.

        Args:
          customer_id: Filter by customer ID (required)

          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          currency_id: Filter by currency ID

          limit: Maximum number of items to return

          resource_id: Filter by resource ID. When omitted, only grants without a resource are returned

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
            "/api/v1/credits/grants",
            page=SyncMyCursorIDPage[GrantListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "customer_id": customer_id,
                        "after": after,
                        "before": before,
                        "created_at": created_at,
                        "currency_id": currency_id,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=GrantListResponse,
        )

    def void(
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
    ) -> CreditGrantResponse:
        """
        Voids an existing credit grant, preventing further consumption of the remaining
        credits.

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
            path_template("/api/v1/credits/grants/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CreditGrantResponse,
        )


class AsyncGrantsResource(AsyncAPIResource):
    """Operations related to credit grants"""

    @cached_property
    def with_raw_response(self) -> AsyncGrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncGrantsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        amount: float,
        currency_id: str,
        customer_id: str,
        display_name: str,
        grant_type: Literal["PAID", "PROMOTIONAL"],
        await_payment_confirmation: bool | Omit = omit,
        billing_information: grant_create_params.BillingInformation | Omit = omit,
        comment: str | Omit = omit,
        cost: grant_create_params.Cost | Omit = omit,
        effective_at: Union[str, datetime] | Omit = omit,
        expire_at: Union[str, datetime] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        payment_collection_method: Literal["CHARGE", "INVOICE", "NONE"] | Omit = omit,
        priority: int | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> CreditGrantResponse:
        """
        Creates a new credit grant for a customer with specified amount, type, and
        optional billing configuration.

        Args:
          amount: The credit amount to grant

          currency_id: The credit currency ID (required)

          customer_id: The customer ID to grant credits to (required)

          display_name: The display name for the credit grant

          grant_type: The type of credit grant (PAID, PROMOTIONAL)

          await_payment_confirmation: Whether to wait for payment confirmation before returning (default: true). When
              false, the request returns immediately while payment (if any) is collected
              asynchronously; check the returned status to see whether the credits are already
              usable.

          billing_information: Billing information for the credit grant, used when the grant has a payment
              collection method that requires collecting payment (e.g. invoice due date,
              billing address).

          comment: An optional comment on the credit grant

          cost: The monetary cost of the credit grant

          effective_at: The date when the credit grant becomes effective

          expire_at: The date when the credit grant expires

          metadata: Additional metadata for the credit grant

          payment_collection_method: The payment collection method (CHARGE, INVOICE, NONE). Optional if the grant has
              no `cost`, since there is nothing to collect payment for. With NONE or CHARGE,
              the grant is active and its credits are usable right away (or as soon as the
              charge succeeds). With INVOICE, the grant stays pending — its credits are not
              usable — until the generated invoice is paid.

          priority: Determines which grant is drawn down first when the customer has multiple active
              grants in the same currency (0-100). Lower numbers are consumed first. Defaults
              to 50 — the same default used for recurring credits granted by a plan or price —
              so without setting this explicitly, draw order against plan-included credits
              falls back to expiration date and grant type. To have this grant consumed before
              or after plan-included credits, set a lower or higher priority than the
              plan/price credit configuration.

          resource_id: The resource ID to scope the grant to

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
            "/api/v1/credits/grants",
            body=await async_maybe_transform(
                {
                    "amount": amount,
                    "currency_id": currency_id,
                    "customer_id": customer_id,
                    "display_name": display_name,
                    "grant_type": grant_type,
                    "await_payment_confirmation": await_payment_confirmation,
                    "billing_information": billing_information,
                    "comment": comment,
                    "cost": cost,
                    "effective_at": effective_at,
                    "expire_at": expire_at,
                    "metadata": metadata,
                    "payment_collection_method": payment_collection_method,
                    "priority": priority,
                    "resource_id": resource_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CreditGrantResponse,
        )

    def list(
        self,
        *,
        customer_id: str,
        after: str | Omit = omit,
        before: str | Omit = omit,
        created_at: grant_list_params.CreatedAt | Omit = omit,
        currency_id: str | Omit = omit,
        limit: int | Omit = omit,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[GrantListResponse, AsyncMyCursorIDPage[GrantListResponse]]:
        """
        Retrieves a paginated list of credit grants for a customer.

        Args:
          customer_id: Filter by customer ID (required)

          after: Return items that come after this cursor

          before: Return items that come before this cursor

          created_at: Filter by creation date using range operators: gt, gte, lt, lte

          currency_id: Filter by currency ID

          limit: Maximum number of items to return

          resource_id: Filter by resource ID. When omitted, only grants without a resource are returned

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
            "/api/v1/credits/grants",
            page=AsyncMyCursorIDPage[GrantListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "customer_id": customer_id,
                        "after": after,
                        "before": before,
                        "created_at": created_at,
                        "currency_id": currency_id,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=GrantListResponse,
        )

    async def void(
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
    ) -> CreditGrantResponse:
        """
        Voids an existing credit grant, preventing further consumption of the remaining
        credits.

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
            path_template("/api/v1/credits/grants/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CreditGrantResponse,
        )


class GrantsResourceWithRawResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_raw_response_wrapper(
            grants.create,
        )
        self.list = to_raw_response_wrapper(
            grants.list,
        )
        self.void = to_raw_response_wrapper(
            grants.void,
        )


class AsyncGrantsResourceWithRawResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_raw_response_wrapper(
            grants.create,
        )
        self.list = async_to_raw_response_wrapper(
            grants.list,
        )
        self.void = async_to_raw_response_wrapper(
            grants.void,
        )


class GrantsResourceWithStreamingResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_streamed_response_wrapper(
            grants.create,
        )
        self.list = to_streamed_response_wrapper(
            grants.list,
        )
        self.void = to_streamed_response_wrapper(
            grants.void,
        )


class AsyncGrantsResourceWithStreamingResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_streamed_response_wrapper(
            grants.create,
        )
        self.list = async_to_streamed_response_wrapper(
            grants.list,
        )
        self.void = async_to_streamed_response_wrapper(
            grants.void,
        )
