# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Iterable
from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ....types.v1_beta.customers import (
    entity_list_params,
    entity_upsert_params,
    entity_archive_params,
    entity_retrieve_params,
    entity_unarchive_params,
)
from ....types.v1_beta.customers.entity_list_response import EntityListResponse
from ....types.v1_beta.customers.entity_upsert_response import EntityUpsertResponse
from ....types.v1_beta.customers.entity_archive_response import EntityArchiveResponse
from ....types.v1_beta.customers.entity_retrieve_response import EntityRetrieveResponse
from ....types.v1_beta.customers.entity_unarchive_response import EntityUnarchiveResponse

__all__ = ["EntitiesResource", "AsyncEntitiesResource"]


class EntitiesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EntitiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return EntitiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EntitiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return EntitiesResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("Use `v1.customers.entities.retrieve` instead.")
    def retrieve(
        self,
        entity_id: str,
        *,
        id: str,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EntityRetrieveResponse:
        """Retrieves a single entity for the given customer by its identifier.

        Deprecated:
        use `GET /api/v1/customers/{id}/entities/{entityId}`.

        Args:
          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not entity_id:
            raise ValueError(f"Expected a non-empty value for `entity_id` but received {entity_id!r}")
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
            path_template("/api/v1-beta/customers/{id}/entities/{entity_id}", id=id, entity_id=entity_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"resource_id": resource_id}, entity_retrieve_params.EntityRetrieveParams),
            ),
            cast_to=EntityRetrieveResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.list` instead.")
    def list(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        entity_type_id: str | Omit = omit,
        include_archived: Literal["true", "false"] | Omit = omit,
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
    ) -> SyncMyCursorIDPage[EntityListResponse]:
        """Retrieves a paginated list of entities for the given customer.

        Deprecated: use
        `GET /api/v1/customers/{id}/entities`.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          entity_type_id: Filter results to entities of a specific entity type, by the type's ID

          include_archived: Whether to include archived entities. One of: true, false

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
            path_template("/api/v1-beta/customers/{id}/entities", id=id),
            page=SyncMyCursorIDPage[EntityListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "entity_type_id": entity_type_id,
                        "include_archived": include_archived,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    entity_list_params.EntityListParams,
                ),
            ),
            model=EntityListResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.archive` instead.")
    def archive(
        self,
        id: str,
        *,
        ids: SequenceNotStr[str],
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
    ) -> EntityArchiveResponse:
        """Archives entities in bulk for the given customer by id.

        Upsert an archived
        entity to restore it. Deprecated: use
        `POST /api/v1/customers/{id}/entities/archive`.

        Args:
          ids: Entity identifiers to act on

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
        return self._post(
            path_template("/api/v1-beta/customers/{id}/entities/archive", id=id),
            body=maybe_transform({"ids": ids}, entity_archive_params.EntityArchiveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform({"resource_id": resource_id}, entity_archive_params.EntityArchiveParams),
            ),
            cast_to=EntityArchiveResponse,
        )

    @typing_extensions.deprecated(
        "Use `v1.customers.entities.upsert` with the entity id to restore an archived entity."
    )
    def unarchive(
        self,
        id: str,
        *,
        ids: SequenceNotStr[str],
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
    ) -> EntityUnarchiveResponse:
        """
        Deprecated: use `PUT /api/v1/customers/{id}/entities` with the entity id to
        restore it. Restores previously archived entities in bulk for the given customer
        by id.

        Args:
          ids: Entity identifiers to act on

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
        return self._post(
            path_template("/api/v1-beta/customers/{id}/entities/unarchive", id=id),
            body=maybe_transform({"ids": ids}, entity_unarchive_params.EntityUnarchiveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform({"resource_id": resource_id}, entity_unarchive_params.EntityUnarchiveParams),
            ),
            cast_to=EntityUnarchiveResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.upsert` instead.")
    def upsert(
        self,
        id: str,
        *,
        entities: Iterable[entity_upsert_params.Entity],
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
    ) -> EntityUpsertResponse:
        """Creates or updates entities in bulk for the given customer.

        Existing entities
        matched by id are updated; new ids are created. An upsert of an archived entity
        restores it. An entity on an archived entity type fails with 400. Deprecated:
        use `PUT /api/v1/customers/{id}/entities`.

        Args:
          entities: List of entities to create or update (1-100 entries)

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
            path_template("/api/v1-beta/customers/{id}/entities", id=id),
            body=maybe_transform({"entities": entities}, entity_upsert_params.EntityUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform({"resource_id": resource_id}, entity_upsert_params.EntityUpsertParams),
            ),
            cast_to=EntityUpsertResponse,
        )


class AsyncEntitiesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncEntitiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEntitiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEntitiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncEntitiesResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("Use `v1.customers.entities.retrieve` instead.")
    async def retrieve(
        self,
        entity_id: str,
        *,
        id: str,
        resource_id: str | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EntityRetrieveResponse:
        """Retrieves a single entity for the given customer by its identifier.

        Deprecated:
        use `GET /api/v1/customers/{id}/entities/{entityId}`.

        Args:
          resource_id: The customer's resource (subscription) whose own governance tree to use. Omit to
              use the customer's tree.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not entity_id:
            raise ValueError(f"Expected a non-empty value for `entity_id` but received {entity_id!r}")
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
            path_template("/api/v1-beta/customers/{id}/entities/{entity_id}", id=id, entity_id=entity_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"resource_id": resource_id}, entity_retrieve_params.EntityRetrieveParams
                ),
            ),
            cast_to=EntityRetrieveResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.list` instead.")
    def list(
        self,
        id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        entity_type_id: str | Omit = omit,
        include_archived: Literal["true", "false"] | Omit = omit,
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
    ) -> AsyncPaginator[EntityListResponse, AsyncMyCursorIDPage[EntityListResponse]]:
        """Retrieves a paginated list of entities for the given customer.

        Deprecated: use
        `GET /api/v1/customers/{id}/entities`.

        Args:
          after: Return items that come after this cursor

          before: Return items that come before this cursor

          entity_type_id: Filter results to entities of a specific entity type, by the type's ID

          include_archived: Whether to include archived entities. One of: true, false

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
            path_template("/api/v1-beta/customers/{id}/entities", id=id),
            page=AsyncMyCursorIDPage[EntityListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "entity_type_id": entity_type_id,
                        "include_archived": include_archived,
                        "limit": limit,
                        "resource_id": resource_id,
                    },
                    entity_list_params.EntityListParams,
                ),
            ),
            model=EntityListResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.archive` instead.")
    async def archive(
        self,
        id: str,
        *,
        ids: SequenceNotStr[str],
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
    ) -> EntityArchiveResponse:
        """Archives entities in bulk for the given customer by id.

        Upsert an archived
        entity to restore it. Deprecated: use
        `POST /api/v1/customers/{id}/entities/archive`.

        Args:
          ids: Entity identifiers to act on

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
        return await self._post(
            path_template("/api/v1-beta/customers/{id}/entities/archive", id=id),
            body=await async_maybe_transform({"ids": ids}, entity_archive_params.EntityArchiveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"resource_id": resource_id}, entity_archive_params.EntityArchiveParams
                ),
            ),
            cast_to=EntityArchiveResponse,
        )

    @typing_extensions.deprecated(
        "Use `v1.customers.entities.upsert` with the entity id to restore an archived entity."
    )
    async def unarchive(
        self,
        id: str,
        *,
        ids: SequenceNotStr[str],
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
    ) -> EntityUnarchiveResponse:
        """
        Deprecated: use `PUT /api/v1/customers/{id}/entities` with the entity id to
        restore it. Restores previously archived entities in bulk for the given customer
        by id.

        Args:
          ids: Entity identifiers to act on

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
        return await self._post(
            path_template("/api/v1-beta/customers/{id}/entities/unarchive", id=id),
            body=await async_maybe_transform({"ids": ids}, entity_unarchive_params.EntityUnarchiveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"resource_id": resource_id}, entity_unarchive_params.EntityUnarchiveParams
                ),
            ),
            cast_to=EntityUnarchiveResponse,
        )

    @typing_extensions.deprecated("Use `v1.customers.entities.upsert` instead.")
    async def upsert(
        self,
        id: str,
        *,
        entities: Iterable[entity_upsert_params.Entity],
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
    ) -> EntityUpsertResponse:
        """Creates or updates entities in bulk for the given customer.

        Existing entities
        matched by id are updated; new ids are created. An upsert of an archived entity
        restores it. An entity on an archived entity type fails with 400. Deprecated:
        use `PUT /api/v1/customers/{id}/entities`.

        Args:
          entities: List of entities to create or update (1-100 entries)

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
            path_template("/api/v1-beta/customers/{id}/entities", id=id),
            body=await async_maybe_transform({"entities": entities}, entity_upsert_params.EntityUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"resource_id": resource_id}, entity_upsert_params.EntityUpsertParams
                ),
            ),
            cast_to=EntityUpsertResponse,
        )


class EntitiesResourceWithRawResponse:
    def __init__(self, entities: EntitiesResource) -> None:
        self._entities = entities

        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                entities.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                entities.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.archive = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                entities.archive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unarchive = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                entities.unarchive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                entities.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncEntitiesResourceWithRawResponse:
    def __init__(self, entities: AsyncEntitiesResource) -> None:
        self._entities = entities

        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                entities.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                entities.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.archive = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                entities.archive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unarchive = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                entities.unarchive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                entities.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class EntitiesResourceWithStreamingResponse:
    def __init__(self, entities: EntitiesResource) -> None:
        self._entities = entities

        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                entities.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                entities.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.archive = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                entities.archive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unarchive = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                entities.unarchive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                entities.upsert,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncEntitiesResourceWithStreamingResponse:
    def __init__(self, entities: AsyncEntitiesResource) -> None:
        self._entities = entities

        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                entities.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                entities.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.archive = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                entities.archive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unarchive = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                entities.unarchive,  # pyright: ignore[reportDeprecated],
            )
        )
        self.upsert = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                entities.upsert,  # pyright: ignore[reportDeprecated],
            )
        )
