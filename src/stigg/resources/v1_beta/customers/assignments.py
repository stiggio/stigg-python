# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Iterable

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
from ....types.v1_beta.customers import assignment_list_params, assignment_upsert_params
from ....types.v1_beta.customers.assignment_list_response import AssignmentListResponse
from ....types.v1_beta.customers.assignment_upsert_response import AssignmentUpsertResponse

__all__ = ["AssignmentsResource", "AsyncAssignmentsResource"]


class AssignmentsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AssignmentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AssignmentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AssignmentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AssignmentsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("Use `v1.customers.entities.entitlements.list` instead.")
    def list(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        currency_id: str | Omit = omit,
        entity_id: str | Omit = omit,
        feature_id: str | Omit = omit,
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
    ) -> SyncMyCursorIDPage[AssignmentListResponse]:
        """Returns a cursor-paginated list of capability assignments for the given
        customer.

        An assignment ties an entity to a capability with a usage limit and
        reset cadence. Deprecated: use
        `GET /api/v1/customers/{id}/entities/entitlements`.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          currency_id: Filter assignments to a specific currency, by its ID. Mutually exclusive with
              `featureId`.

          entity_id: Filter assignments to a specific entity ID

          feature_id: Filter assignments to a specific feature, by its ID. Mutually exclusive with
              `currencyId`.

          limit: Maximum number of items to return

          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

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
            path_template("/api/v1-beta/customers/{id}/assignments", id=id),
            page=SyncMyCursorIDPage[AssignmentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "currency_id": currency_id,
                        "entity_id": entity_id,
                        "feature_id": feature_id,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    assignment_list_params.AssignmentListParams,
                ),
            ),
            model=AssignmentListResponse,
        )

    @typing_extensions.deprecated(
        "Use `v1.customers.entities.entitlements.upsert` instead. Its body key is `entityEntitlements`."
    )
    def upsert(
        self,
        id: str,
        *,
        assignments: Iterable[assignment_upsert_params.Assignment],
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
    ) -> AssignmentUpsertResponse:
        """Batched create-or-update of capability assignments.

        Existing assignments matched
        by (entityId, capabilityId) are updated; new pairs are created. On update,
        omitted fields (usageLimit, cadence) are preserved; on create both are required
        by the governance service. Deprecated: use
        `PUT /api/v1/customers/{id}/entities/entitlements` with the body key
        `entityEntitlements`.

        Args:
          assignments: Assignments to upsert (1–100 per request)

          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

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
        return self._put(
            path_template("/api/v1-beta/customers/{id}/assignments", id=id),
            body=maybe_transform({"assignments": assignments}, assignment_upsert_params.AssignmentUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform({"resource_id": resource_id}, assignment_upsert_params.AssignmentUpsertParams),
            ),
            cast_to=AssignmentUpsertResponse,
        )


class AsyncAssignmentsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAssignmentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAssignmentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAssignmentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncAssignmentsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("Use `v1.customers.entities.entitlements.list` instead.")
    def list(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        currency_id: str | Omit = omit,
        entity_id: str | Omit = omit,
        feature_id: str | Omit = omit,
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
    ) -> AsyncPaginator[AssignmentListResponse, AsyncMyCursorIDPage[AssignmentListResponse]]:
        """Returns a cursor-paginated list of capability assignments for the given
        customer.

        An assignment ties an entity to a capability with a usage limit and
        reset cadence. Deprecated: use
        `GET /api/v1/customers/{id}/entities/entitlements`.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          currency_id: Filter assignments to a specific currency, by its ID. Mutually exclusive with
              `featureId`.

          entity_id: Filter assignments to a specific entity ID

          feature_id: Filter assignments to a specific feature, by its ID. Mutually exclusive with
              `currencyId`.

          limit: Maximum number of items to return

          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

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
            path_template("/api/v1-beta/customers/{id}/assignments", id=id),
            page=AsyncMyCursorIDPage[AssignmentListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "currency_id": currency_id,
                        "entity_id": entity_id,
                        "feature_id": feature_id,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    assignment_list_params.AssignmentListParams,
                ),
            ),
            model=AssignmentListResponse,
        )

    @typing_extensions.deprecated(
        "Use `v1.customers.entities.entitlements.upsert` instead. Its body key is `entityEntitlements`."
    )
    async def upsert(
        self,
        id: str,
        *,
        assignments: Iterable[assignment_upsert_params.Assignment],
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
    ) -> AssignmentUpsertResponse:
        """Batched create-or-update of capability assignments.

        Existing assignments matched
        by (entityId, capabilityId) are updated; new pairs are created. On update,
        omitted fields (usageLimit, cadence) are preserved; on create both are required
        by the governance service. Deprecated: use
        `PUT /api/v1/customers/{id}/entities/entitlements` with the body key
        `entityEntitlements`.

        Args:
          assignments: Assignments to upsert (1–100 per request)

          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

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
        return await self._put(
            path_template("/api/v1-beta/customers/{id}/assignments", id=id),
            body=await async_maybe_transform(
                {"assignments": assignments}, assignment_upsert_params.AssignmentUpsertParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"resource_id": resource_id}, assignment_upsert_params.AssignmentUpsertParams
                ),
            ),
            cast_to=AssignmentUpsertResponse,
        )


class AssignmentsResourceWithRawResponse:
    def __init__(self, assignments: AssignmentsResource) -> None:
        self._assignments = assignments

        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                assignments.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                assignments.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncAssignmentsResourceWithRawResponse:
    def __init__(self, assignments: AsyncAssignmentsResource) -> None:
        self._assignments = assignments

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                assignments.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                assignments.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class AssignmentsResourceWithStreamingResponse:
    def __init__(self, assignments: AssignmentsResource) -> None:
        self._assignments = assignments

        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                assignments.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                assignments.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncAssignmentsResourceWithStreamingResponse:
    def __init__(self, assignments: AsyncAssignmentsResource) -> None:
        self._assignments = assignments

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                assignments.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                assignments.upsert,  # pyright: ignore[reportDeprecated],
            )
        )
