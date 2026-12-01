# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["AssignmentUpsertParams", "Assignment"]


class AssignmentUpsertParams(TypedDict, total=False):
    assignments: Required[Iterable[Assignment]]
    """Assignments to upsert (1–100 per request)"""

    resource_id: Annotated[str, PropertyInfo(alias="resourceId")]
    """The customer's resource (subscription) whose own governance tree to use.

    Omit to use the customer's tree.
    """

    x_account_id: Annotated[str, PropertyInfo(alias="X-ACCOUNT-ID")]

    x_environment_id: Annotated[str, PropertyInfo(alias="X-ENVIRONMENT-ID")]


class Assignment(TypedDict, total=False):
    """A single assignment to create or update.

    Identify the capability with exactly one of `featureId` or `currencyId`. The natural key is the `(entityId, capability, scopeEntityIds)` triple. On create both `usageLimit` and `cadence` are required; on update they may be omitted individually to preserve the existing value.
    """

    entity_id: Required[Annotated[str, PropertyInfo(alias="entityId")]]
    """The entity ID this assignment is attached to"""

    cadence: str
    """
    Usage-reset cadence (required on create) as an ISO-8601 single-unit duration,
    e.g. `P1M`, `P30D`, `PT1M`.
    """

    currency_id: Annotated[str, PropertyInfo(alias="currencyId")]
    """Currency ID this assignment grants (credit budgets).

    Mutually exclusive with `featureId`.
    """

    feature_id: Annotated[str, PropertyInfo(alias="featureId")]
    """Feature ID this assignment grants. Mutually exclusive with `currencyId`."""

    parent_id: Annotated[Optional[str], PropertyInfo(alias="parentId")]
    """Parent entity ID in the hierarchy.

    Omit to leave the current parent untouched (a new node defaults to a root);
    `null` detaches to a root; an ID sets or changes the parent. Reparenting or
    detaching an existing node is leaf-only; place a parent before its children, or
    in the same batch.
    """

    scope_entity_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="scopeEntityIds")]
    """
    Dimension-scoped sub-budget: the set of entity IDs this budget applies to
    (order-insensitive, unique, at most 5). Omit or leave empty for the node-wide
    budget.
    """

    usage_limit: Annotated[Optional[float], PropertyInfo(alias="usageLimit")]
    """Maximum usage allowed within one cadence window (required on create)"""
