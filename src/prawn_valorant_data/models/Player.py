#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("Player",)

from typing import NamedTuple
from uuid import UUID
from datetime import datetime

from .Team import Team
from .Region import Region


class Player(NamedTuple):
    puuid: UUID
    riot_name: str
    riot_tag: str
    tracking_enabled: bool

    region: Region

    started_tracking_at: datetime
    last_update_at: datetime

    class MatchDetails(NamedTuple):
        class Stats(NamedTuple):
            score: int
            kills: int
            deaths: int
            assists: int
            headshots: int
            bodyshots: int
            legshots: int
            damage_dealt: int
            damage_received: int

        class Performance(NamedTuple):
            score: float | None
            trades: float | None
            adjusted_kills: float | None
            adjusted_deaths: float | None
            plants: float | None
            defuses: float | None
            afk_rounds: float | None

        class Ability(NamedTuple):
            grenade: int | None
            ability1: int | None
            ability2: int | None
            ultimate: int | None

        class Economy(NamedTuple):
            total_spend: int
            total_loadout_value: int

        team: Team

        agent_id: str
        agent_name: str

        stats: Stats
        performance: Performance
        economy: Economy

