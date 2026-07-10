from __future__ import annotations

from typing import Any

from .. import models
from .base import BaseResource


class CampaignsResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
    ) -> models.CampaignListResponse:
        return self._client._request(
            "GET",
            "/api/v1/campaigns",
            params={"limit": limit, "offset": offset, "status": status},
            response_model=models.CampaignListResponse,
        )

    def create(
        self,
        payload: models.CampaignCreateRequest | dict[str, Any],
    ) -> models.CampaignResponse:
        return self._client._request(
            "POST",
            "/api/v1/campaigns",
            json_body=payload,
            response_model=models.CampaignResponse,
        )

    def get(self, campaign_id: str) -> models.CampaignResponse:
        return self._client._request(
            "GET",
            f"/api/v1/campaigns/{campaign_id}",
            response_model=models.CampaignResponse,
        )

    def update(
        self,
        campaign_id: str,
        payload: models.CampaignUpdateRequest | dict[str, Any],
    ) -> models.CampaignResponse:
        return self._client._request(
            "PATCH",
            f"/api/v1/campaigns/{campaign_id}",
            json_body=payload,
            response_model=models.CampaignResponse,
        )

    def delete(self, campaign_id: str) -> None:
        self._client._request("DELETE", f"/api/v1/campaigns/{campaign_id}")
        return None

    def execute(self, campaign_id: str) -> models.CampaignExecuteResponse:
        return self._client._request(
            "POST",
            f"/api/v1/campaigns/{campaign_id}/execute",
            response_model=models.CampaignExecuteResponse,
        )

    def pause(self, campaign_id: str) -> models.CampaignActionResponse:
        return self._client._request(
            "POST",
            f"/api/v1/campaigns/{campaign_id}/pause",
            response_model=models.CampaignActionResponse,
        )

    def resume(self, campaign_id: str) -> models.CampaignActionResponse:
        return self._client._request(
            "POST",
            f"/api/v1/campaigns/{campaign_id}/resume",
            response_model=models.CampaignActionResponse,
        )

    def cancel(self, campaign_id: str) -> models.CampaignActionResponse:
        return self._client._request(
            "POST",
            f"/api/v1/campaigns/{campaign_id}/cancel",
            response_model=models.CampaignActionResponse,
        )


__all__ = ["CampaignsResource"]
