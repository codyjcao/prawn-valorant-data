#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("PlayerPerformance",)

from enum import auto, Enum
from uuid import UUID

from pydantic import BaseModel


class PlayerPerformance(BaseModel):
    class Team(Enum):
        BLUE = auto()
        RED = auto()
        OTHER = auto()

    class Stats(BaseModel):
        score: int
        kills: int
        deaths: int
        assists: int
        headshots: int
        bodyshots: int
        legshots: int
        damage_dealt: int
        damage_received: int

    class Performance(BaseModel):
        score: float
        trades: float
        adjusted_kills: float
        adjusted_deaths: float
        plants: float | None
        defuses: float | None
        afk_rounds: int | None

    class Ability(BaseModel):
        grenade: int | None
        ability1: int | None
        ability2: int | None
        ultimate: int | None

    class Economy(BaseModel):
        total_spend: int
        total_loadout_value: int

    player_id: UUID
    match_id: UUID
    party_id: UUID

    team: Team

    agent_id: UUID
    agent_name: str

    stats: Stats
    performance: Performance
    economy: Economy
