# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import maybe_transform, strip_not_given, async_maybe_transform
from .beta.beta import (
    BetaResource,
    AsyncBetaResource,
    BetaResourceWithRawResponse,
    AsyncBetaResourceWithRawResponse,
    BetaResourceWithStreamingResponse,
    AsyncBetaResourceWithStreamingResponse,
)
from ...._compat import cached_property
from ....types.v1 import event_report_params, event_estimate_params
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from .data_export.data_export import (
    DataExportResource,
    AsyncDataExportResource,
    DataExportResourceWithRawResponse,
    AsyncDataExportResourceWithRawResponse,
    DataExportResourceWithStreamingResponse,
    AsyncDataExportResourceWithStreamingResponse,
)
from ....types.v1.event_report_response import EventReportResponse
from ....types.v1.event_estimate_response import EventEstimateResponse

__all__ = ["EventsResource", "AsyncEventsResource"]


class EventsResource(SyncAPIResource):
    """Operations related to usage & metering"""

    @cached_property
    def data_export(self) -> DataExportResource:
        return DataExportResource(self._client)

    @cached_property
    def beta(self) -> BetaResource:
        return BetaResource(self._client)

    @cached_property
    def with_raw_response(self) -> EventsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return EventsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EventsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return EventsResourceWithStreamingResponse(self)

    def estimate(
        self,
        *,
        customer_id: str,
        event_name: str,
        dimensions: Dict[str, Union[str, float, bool]] | Omit = omit,
        resource_id: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EventEstimateResponse:
        """Estimates the credit cost of a usage event without ingesting it.

        Returns the
        estimated cost per credit currency, the current balance, and the balance after
        the estimated consumption.

        Args:
          customer_id: Customer id

          event_name: The name of the usage event

          dimensions: Dimensions associated with the usage event

          resource_id: The customer resource this usage applies to. Optional — only required if the
              customer has multiple resources (for example, one subscription per workspace or
              site) and usage needs to be tracked separately per resource; omit it to report
              usage at the customer level.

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
            "/api/v1/events/estimate",
            body=maybe_transform(
                {
                    "customer_id": customer_id,
                    "event_name": event_name,
                    "dimensions": dimensions,
                    "resource_id": resource_id,
                },
                event_estimate_params.EventEstimateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EventEstimateResponse,
        )

    def report(
        self,
        *,
        events: Iterable[event_report_params.Event],
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EventReportResponse:
        """Reports raw usage events for event-based metering.

        Events are validated and
        stored synchronously, then aggregated into usage totals asynchronously.

        Args:
          events: A list of usage events to report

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
            "/api/v1/events",
            body=maybe_transform({"events": events}, event_report_params.EventReportParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EventReportResponse,
        )


class AsyncEventsResource(AsyncAPIResource):
    """Operations related to usage & metering"""

    @cached_property
    def data_export(self) -> AsyncDataExportResource:
        return AsyncDataExportResource(self._client)

    @cached_property
    def beta(self) -> AsyncBetaResource:
        return AsyncBetaResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncEventsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/stiggio/stigg-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEventsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEventsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/stiggio/stigg-python#with_streaming_response
        """
        return AsyncEventsResourceWithStreamingResponse(self)

    async def estimate(
        self,
        *,
        customer_id: str,
        event_name: str,
        dimensions: Dict[str, Union[str, float, bool]] | Omit = omit,
        resource_id: Optional[str] | Omit = omit,
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EventEstimateResponse:
        """Estimates the credit cost of a usage event without ingesting it.

        Returns the
        estimated cost per credit currency, the current balance, and the balance after
        the estimated consumption.

        Args:
          customer_id: Customer id

          event_name: The name of the usage event

          dimensions: Dimensions associated with the usage event

          resource_id: The customer resource this usage applies to. Optional — only required if the
              customer has multiple resources (for example, one subscription per workspace or
              site) and usage needs to be tracked separately per resource; omit it to report
              usage at the customer level.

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
            "/api/v1/events/estimate",
            body=await async_maybe_transform(
                {
                    "customer_id": customer_id,
                    "event_name": event_name,
                    "dimensions": dimensions,
                    "resource_id": resource_id,
                },
                event_estimate_params.EventEstimateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EventEstimateResponse,
        )

    async def report(
        self,
        *,
        events: Iterable[event_report_params.Event],
        x_account_id: str | Omit = omit,
        x_environment_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> EventReportResponse:
        """Reports raw usage events for event-based metering.

        Events are validated and
        stored synchronously, then aggregated into usage totals asynchronously.

        Args:
          events: A list of usage events to report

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
            "/api/v1/events",
            body=await async_maybe_transform({"events": events}, event_report_params.EventReportParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=EventReportResponse,
        )


class EventsResourceWithRawResponse:
    def __init__(self, events: EventsResource) -> None:
        self._events = events

        self.estimate = to_raw_response_wrapper(
            events.estimate,
        )
        self.report = to_raw_response_wrapper(
            events.report,
        )

    @cached_property
    def data_export(self) -> DataExportResourceWithRawResponse:
        return DataExportResourceWithRawResponse(self._events.data_export)

    @cached_property
    def beta(self) -> BetaResourceWithRawResponse:
        return BetaResourceWithRawResponse(self._events.beta)


class AsyncEventsResourceWithRawResponse:
    def __init__(self, events: AsyncEventsResource) -> None:
        self._events = events

        self.estimate = async_to_raw_response_wrapper(
            events.estimate,
        )
        self.report = async_to_raw_response_wrapper(
            events.report,
        )

    @cached_property
    def data_export(self) -> AsyncDataExportResourceWithRawResponse:
        return AsyncDataExportResourceWithRawResponse(self._events.data_export)

    @cached_property
    def beta(self) -> AsyncBetaResourceWithRawResponse:
        return AsyncBetaResourceWithRawResponse(self._events.beta)


class EventsResourceWithStreamingResponse:
    def __init__(self, events: EventsResource) -> None:
        self._events = events

        self.estimate = to_streamed_response_wrapper(
            events.estimate,
        )
        self.report = to_streamed_response_wrapper(
            events.report,
        )

    @cached_property
    def data_export(self) -> DataExportResourceWithStreamingResponse:
        return DataExportResourceWithStreamingResponse(self._events.data_export)

    @cached_property
    def beta(self) -> BetaResourceWithStreamingResponse:
        return BetaResourceWithStreamingResponse(self._events.beta)


class AsyncEventsResourceWithStreamingResponse:
    def __init__(self, events: AsyncEventsResource) -> None:
        self._events = events

        self.estimate = async_to_streamed_response_wrapper(
            events.estimate,
        )
        self.report = async_to_streamed_response_wrapper(
            events.report,
        )

    @cached_property
    def data_export(self) -> AsyncDataExportResourceWithStreamingResponse:
        return AsyncDataExportResourceWithStreamingResponse(self._events.data_export)

    @cached_property
    def beta(self) -> AsyncBetaResourceWithStreamingResponse:
        return AsyncBetaResourceWithStreamingResponse(self._events.beta)
