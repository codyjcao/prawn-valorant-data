#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("HenrikDevProvider",)

from datetime import datetime
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from prawn_valorant_data.models import Match, Player, Region, Team

from .MatchProvider import MatchProvider
from .IdProvider import IdProvider


class HenrikDevProvider(MatchProvider, IdProvider):
    BASE_URL = "https://api.henrikdev.xyz/valorant"

    def __init__(self, api_key: str):
        self.client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers={"Authorization": api_key},
            timeout=30.0,
        )

    async def get_account(self, name: str, tag: str) -> dict[str, Any]:
        """Return HenrikDev's account data for a Riot ID."""
        response = await self.client.get(
            f"/v2/account/{quote(name, safe='')}/{quote(tag, safe='')}"
        )
        response.raise_for_status()
        return response.json()["data"]

    async def get_puuid(self, name: str, tag: str) -> UUID:
        account = await self.get_account(name, tag)
        return UUID(account["puuid"])

    async def get_riot_id(self, puuid: UUID) -> tuple[str, str]:
        response = await self.client.get(f"/v2/by-puuid/account/{puuid}")
        response.raise_for_status()
        account = response.json()["data"]
        return account["name"], account["tag"]

    async def get_matches(
        self,
        puuid: UUID,
        region: Region,
        size: int = 10,
        start: int = 0,
    ) -> list[Match]:
        """Return PC competitive matches in API order."""
        region_code = self._serialize_region(region)
        response = await self.client.get(
            f"/v4/by-puuid/matches/{region_code}/pc/{puuid}",
            params={
                "size": size,
                "start": start,
                "mode": "competitive",
            },
        )
        response.raise_for_status()
        matches = response.json()["data"]
        if not isinstance(matches, list):
            raise ValueError("HenrikDev match history data must be a list")
        return [self._parse_match(match, region) for match in matches]

    async def close(self) -> None:
        await self.client.aclose()

    @staticmethod
    def _serialize_region(region: Region) -> str:
        match region:
            case Region.NA:
                return "na"
            case Region.EU:
                return "eu"
            case Region.AP:
                return "ap"
            case Region.LATAM:
                return "latam"
            case Region.KR:
                return "kr"
            case Region.BR:
                return "br"
            case _:
                raise ValueError(f"Unsupported region: {region!r}")

    @staticmethod
    def _deserialize_region(code: str) -> Region:
        match code.lower():
            case "na":
                return Region.NA
            case "eu":
                return Region.EU
            case "ap":
                return Region.AP
            case "latam":
                return Region.LATAM
            case "kr":
                return Region.KR
            case "br":
                return Region.BR
            case _:
                raise ValueError(f"Unknown HenrikDev region code: {code!r}")

    @staticmethod
    def _parse_match(data: dict[str, Any], region: Region) -> Match:
        if not isinstance(data, dict) or not isinstance(data.get("metadata"), dict):
            raise ValueError("HenrikDev match is missing its metadata")
        metadata = data["metadata"]
        match_id = metadata.get("match_id", "unknown")

        try:
            region_code = metadata.get("region")
            match_region = HenrikDevProvider._deserialize_region(region_code) if region_code else region
            red_score, blue_score = HenrikDevProvider._parse_scores(data["teams"])
            return Match(
                match_id=UUID(metadata["match_id"]),
                players=[HenrikDevProvider._parse_player(player) for player in data["players"]],
                red_score=red_score,
                blue_score=blue_score,
                start_time=datetime.fromisoformat(metadata["started_at"]),
                map=metadata["map"]["name"],
                season=UUID(metadata["season"]["id"]),
                duration_ms=metadata["game_length_in_ms"],
                cluster=metadata.get("cluster"),
                region=match_region,
            )
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"Cannot convert HenrikDev match {match_id}: {error}") from error

    @staticmethod
    def _parse_scores(teams: list[dict[str, Any]]) -> tuple[int, int]:
        scores_by_team = {
            team["team_id"].casefold(): team["rounds"]["won"]
            for team in teams
        }
        if not {"blue", "red"} <= scores_by_team.keys():
            raise ValueError("Competitive matches require both Blue and Red team scores")
        red_score, blue_score = scores_by_team["red"], scores_by_team["blue"]
        if any(type(score) is not int or score < 0 for score in (red_score, blue_score)):
            raise ValueError("Competitive team scores must be non-negative integers")
        return red_score, blue_score

    @staticmethod
    def _parse_player(data: dict[str, Any]) -> tuple[UUID, Player.MatchDetails]:
        puuid = data["puuid"]
        details = Player.MatchDetails
        stats = data["stats"]
        economy = data["economy"]
        agent = data["agent"]
        team_id = data["team_id"]
        team_type = {"red": Team.RED, "blue": Team.BLUE}.get(team_id.casefold())
        team = team_type() if team_type is not None else Team.OTHER(team_id)

        return UUID(puuid), details(
            team=team,
            agent_id=agent["id"],
            agent_name=agent["name"],
            stats=details.Stats(
                score=stats["score"],
                kills=stats["kills"],
                deaths=stats["deaths"],
                assists=stats["assists"],
                headshots=stats["headshots"],
                bodyshots=stats["bodyshots"],
                legshots=stats["legshots"],
                damage_dealt=stats["damage"]["dealt"],
                damage_received=stats["damage"]["received"],
            ),
            performance=HenrikDevProvider._parse_performance(data),
            economy=details.Economy(
                total_spend=economy["spent"]["overall"],
                total_loadout_value=economy["loadout_value"]["overall"],
            ),
        )

    @staticmethod
    def _parse_performance(data: dict[str, Any]) -> Player.MatchDetails.Performance:
        performance = data.get("performance") or {}
        breakdown = performance.get("breakdown") or {}
        behavior = data.get("behavior") or {}

        return Player.MatchDetails.Performance(
            score=performance.get("score"),
            trades=breakdown.get("trades"),
            adjusted_kills=breakdown.get("adjusted_kills"),
            adjusted_deaths=breakdown.get("adjusted_deaths"),
            plants=breakdown.get("plants"),
            defuses=breakdown.get("defuses"),
            afk_rounds=behavior.get("afk_rounds"),
        )
