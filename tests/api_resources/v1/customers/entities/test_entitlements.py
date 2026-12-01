# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from stigg import Stigg, AsyncStigg
from tests.utils import assert_matches_type
from stigg.pagination import SyncMyCursorIDPage, AsyncMyCursorIDPage
from stigg.types.v1.customers.entities import (
    EntitlementListResponse,
    EntitlementUpsertResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEntitlements:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Stigg) -> None:
        entitlement = client.v1.customers.entities.entitlements.list(
            id="id",
        )
        assert_matches_type(SyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Stigg) -> None:
        entitlement = client.v1.customers.entities.entitlements.list(
            id="id",
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            before="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            currency_id="currencyId",
            entity_id="entityId",
            feature_id="featureId",
            limit=1,
            resource_id="resourceId",
            x_account_id="X-ACCOUNT-ID",
            x_environment_id="X-ENVIRONMENT-ID",
        )
        assert_matches_type(SyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Stigg) -> None:
        response = client.v1.customers.entities.entitlements.with_raw_response.list(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entitlement = response.parse()
        assert_matches_type(SyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Stigg) -> None:
        with client.v1.customers.entities.entitlements.with_streaming_response.list(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entitlement = response.parse()
            assert_matches_type(SyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Stigg) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.v1.customers.entities.entitlements.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert(self, client: Stigg) -> None:
        entitlement = client.v1.customers.entities.entitlements.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        )
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params(self, client: Stigg) -> None:
        entitlement = client.v1.customers.entities.entitlements.upsert(
            id="id",
            entity_entitlements=[
                {
                    "entity_id": "workspace-001",
                    "cadence": "P1M",
                    "currency_id": "currencyId",
                    "feature_id": "compute-minutes",
                    "has_soft_limit": True,
                    "parent_id": "parentId",
                    "scope_entity_ids": ["NxI"],
                    "usage_limit": 1000,
                },
                {
                    "entity_id": "workspace-002",
                    "cadence": "P1M",
                    "currency_id": "cred-type-tokens",
                    "feature_id": "featureId",
                    "has_soft_limit": True,
                    "parent_id": "workspace-001",
                    "scope_entity_ids": ["user-1"],
                    "usage_limit": 2000,
                },
            ],
            resource_id="resourceId",
            x_account_id="X-ACCOUNT-ID",
            x_environment_id="X-ENVIRONMENT-ID",
        )
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert(self, client: Stigg) -> None:
        response = client.v1.customers.entities.entitlements.with_raw_response.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entitlement = response.parse()
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert(self, client: Stigg) -> None:
        with client.v1.customers.entities.entitlements.with_streaming_response.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entitlement = response.parse()
            assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert(self, client: Stigg) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.v1.customers.entities.entitlements.with_raw_response.upsert(
                id="",
                entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
            )


class TestAsyncEntitlements:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncStigg) -> None:
        entitlement = await async_client.v1.customers.entities.entitlements.list(
            id="id",
        )
        assert_matches_type(AsyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncStigg) -> None:
        entitlement = await async_client.v1.customers.entities.entitlements.list(
            id="id",
            after="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            before="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            currency_id="currencyId",
            entity_id="entityId",
            feature_id="featureId",
            limit=1,
            resource_id="resourceId",
            x_account_id="X-ACCOUNT-ID",
            x_environment_id="X-ENVIRONMENT-ID",
        )
        assert_matches_type(AsyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncStigg) -> None:
        response = await async_client.v1.customers.entities.entitlements.with_raw_response.list(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entitlement = await response.parse()
        assert_matches_type(AsyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncStigg) -> None:
        async with async_client.v1.customers.entities.entitlements.with_streaming_response.list(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entitlement = await response.parse()
            assert_matches_type(AsyncMyCursorIDPage[EntitlementListResponse], entitlement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncStigg) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.v1.customers.entities.entitlements.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert(self, async_client: AsyncStigg) -> None:
        entitlement = await async_client.v1.customers.entities.entitlements.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        )
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params(self, async_client: AsyncStigg) -> None:
        entitlement = await async_client.v1.customers.entities.entitlements.upsert(
            id="id",
            entity_entitlements=[
                {
                    "entity_id": "workspace-001",
                    "cadence": "P1M",
                    "currency_id": "currencyId",
                    "feature_id": "compute-minutes",
                    "has_soft_limit": True,
                    "parent_id": "parentId",
                    "scope_entity_ids": ["NxI"],
                    "usage_limit": 1000,
                },
                {
                    "entity_id": "workspace-002",
                    "cadence": "P1M",
                    "currency_id": "cred-type-tokens",
                    "feature_id": "featureId",
                    "has_soft_limit": True,
                    "parent_id": "workspace-001",
                    "scope_entity_ids": ["user-1"],
                    "usage_limit": 2000,
                },
            ],
            resource_id="resourceId",
            x_account_id="X-ACCOUNT-ID",
            x_environment_id="X-ENVIRONMENT-ID",
        )
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert(self, async_client: AsyncStigg) -> None:
        response = await async_client.v1.customers.entities.entitlements.with_raw_response.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entitlement = await response.parse()
        assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert(self, async_client: AsyncStigg) -> None:
        async with async_client.v1.customers.entities.entitlements.with_streaming_response.upsert(
            id="id",
            entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entitlement = await response.parse()
            assert_matches_type(EntitlementUpsertResponse, entitlement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert(self, async_client: AsyncStigg) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.v1.customers.entities.entitlements.with_raw_response.upsert(
                id="",
                entity_entitlements=[{"entity_id": "workspace-001"}, {"entity_id": "workspace-002"}],
            )
