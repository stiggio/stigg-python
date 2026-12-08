# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, strip_not_given
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.v1.subscriptions.cancel_subscription import CancelSubscription

__all__ = ["FutureUpdateResource", "AsyncFutureUpdateResource"]


class FutureUpdateResource(SyncAPIResource):
    """Operations related to subscriptions"""

    @cached_property
    def with_raw_response(self) -> FutureUpdateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return FutureUpdateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FutureUpdateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return FutureUpdateResourceWithStreamingResponse(self)

    def cancel_pending_payment(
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
    ) -> CancelSubscription:
        """
        Cancels a subscription update that is pending payment completion.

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
        return self._delete(
            path_template("/api/v1/subscriptions/{id}/future-update/pending-payment", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CancelSubscription,
        )

    def cancel_schedule(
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
    ) -> CancelSubscription:
        """
        Cancels a scheduled subscription update, such as a future downgrade or plan
        change.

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
        return self._delete(
            path_template("/api/v1/subscriptions/{id}/future-update/schedule", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CancelSubscription,
        )


class AsyncFutureUpdateResource(AsyncAPIResource):
    """Operations related to subscriptions"""

    @cached_property
    def with_raw_response(self) -> AsyncFutureUpdateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFutureUpdateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFutureUpdateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncFutureUpdateResourceWithStreamingResponse(self)

    async def cancel_pending_payment(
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
    ) -> CancelSubscription:
        """
        Cancels a subscription update that is pending payment completion.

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
        return await self._delete(
            path_template("/api/v1/subscriptions/{id}/future-update/pending-payment", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CancelSubscription,
        )

    async def cancel_schedule(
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
    ) -> CancelSubscription:
        """
        Cancels a scheduled subscription update, such as a future downgrade or plan
        change.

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
        return await self._delete(
            path_template("/api/v1/subscriptions/{id}/future-update/schedule", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=CancelSubscription,
        )


class FutureUpdateResourceWithRawResponse:
    def __init__(self, future_update: FutureUpdateResource) -> None:
        self._future_update = future_update

        self.cancel_pending_payment = to_raw_response_wrapper(
            future_update.cancel_pending_payment,
        )
        self.cancel_schedule = to_raw_response_wrapper(
            future_update.cancel_schedule,
        )


class AsyncFutureUpdateResourceWithRawResponse:
    def __init__(self, future_update: AsyncFutureUpdateResource) -> None:
        self._future_update = future_update

        self.cancel_pending_payment = async_to_raw_response_wrapper(
            future_update.cancel_pending_payment,
        )
        self.cancel_schedule = async_to_raw_response_wrapper(
            future_update.cancel_schedule,
        )


class FutureUpdateResourceWithStreamingResponse:
    def __init__(self, future_update: FutureUpdateResource) -> None:
        self._future_update = future_update

        self.cancel_pending_payment = to_streamed_response_wrapper(
            future_update.cancel_pending_payment,
        )
        self.cancel_schedule = to_streamed_response_wrapper(
            future_update.cancel_schedule,
        )


class AsyncFutureUpdateResourceWithStreamingResponse:
    def __init__(self, future_update: AsyncFutureUpdateResource) -> None:
        self._future_update = future_update

        self.cancel_pending_payment = async_to_streamed_response_wrapper(
            future_update.cancel_pending_payment,
        )
        self.cancel_schedule = async_to_streamed_response_wrapper(
            future_update.cancel_schedule,
        )
