# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["EntityUnarchiveParams"]


class EntityUnarchiveParams(TypedDict, total=False):
    ids: Required[SequenceNotStr[str]]
    """Entity identifiers to act on"""

    resource_id: Annotated[str, PropertyInfo(alias="resourceId")]
    """The customer's resource (subscription) whose own governance tree to use.

    Omit to use the customer's tree.
    """

    x_account_id: Annotated[str, PropertyInfo(alias="X-ACCOUNT-ID")]

    x_environment_id: Annotated[str, PropertyInfo(alias="X-ENVIRONMENT-ID")]
