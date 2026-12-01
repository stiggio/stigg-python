# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["EntityRetrieveParams"]


class EntityRetrieveParams(TypedDict, total=False):
    id: Required[str]

    resource_id: Annotated[str, PropertyInfo(alias="resourceId")]
    """The customer's resource (subscription) whose own governance tree to use.

    Omit to use the customer's tree.
    """

    x_account_id: Annotated[str, PropertyInfo(alias="X-ACCOUNT-ID")]

    x_environment_id: Annotated[str, PropertyInfo(alias="X-ENVIRONMENT-ID")]
