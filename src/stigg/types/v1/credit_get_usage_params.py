# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["CreditGetUsageParams"]


class CreditGetUsageParams(TypedDict, total=False):
    customer_id: Required[Annotated[str, PropertyInfo(alias="customerId")]]
    """Filter by customer ID (required)"""

    after: str
    """Return items that come after this cursor"""

    before: str
    """Return items that come before this cursor"""

    currency_id: Annotated[str, PropertyInfo(alias="currencyId")]
    """Filter by currency ID.

    Optional. When omitted, defaults to the oldest active currency in the
    environment by creation date. Archived currencies are excluded from the default.
    If the default currency has no usage for this customer, `series` is empty. The
    response's `currency` field shows which currency was used
    """

    end_date: Annotated[Union[str, datetime], PropertyInfo(alias="endDate", format="iso8601")]
    """End date for the credit usage time range (ISO 8601).

    Defaults to now when startDate is provided
    """

    group_by: Annotated[str, PropertyInfo(alias="groupBy")]
    """
    Comma-separated list of keys to group usage series by: up to 3 custom dimension
    keys, optionally combined with the reserved key `featureId` to also split each
    series by feature (e.g. `featureId,userId`). Each key matches
    /^[a-zA-Z0-9_$-]+$/
    """

    limit: int
    """Maximum number of items to return"""

    resource_id: Annotated[str, PropertyInfo(alias="resourceId")]
    """Filter by resource ID"""

    start_date: Annotated[Union[str, datetime], PropertyInfo(alias="startDate", format="iso8601")]
    """Start date for the credit usage time range (ISO 8601).

    Takes precedence over timeRange when provided
    """

    time_range: Annotated[Literal["LAST_DAY", "LAST_WEEK", "LAST_MONTH", "LAST_YEAR"], PropertyInfo(alias="timeRange")]
    """Time range for usage data (LAST_DAY, LAST_WEEK, LAST_MONTH, LAST_YEAR).

    Defaults to LAST_MONTH
    """

    x_account_id: Annotated[str, PropertyInfo(alias="X-ACCOUNT-ID")]

    x_environment_id: Annotated[str, PropertyInfo(alias="X-ENVIRONMENT-ID")]
