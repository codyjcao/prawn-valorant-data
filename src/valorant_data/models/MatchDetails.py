#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("MatchDetails",)

from enum import IntEnum, auto
from uuid import UUID
from datetime import datetime

from tagged_enum import TaggedEnum
from pydantic import BaseModel


class MatchDetails(BaseModel):
    class MatchType(TaggedEnum):
        COMPETITIVE = None
        QUICK_PLAY = None
        DEATHMATCH = None
        TEAM_DEATHMATCH = None
        SWIFT_PLAY = None
        OTHER = str

    class Region(IntEnum):
        NA = auto()
        EU = auto()
        AP = auto()
        LATAM = auto()
        KR = auto()
        BR = auto()

    match_id: UUID
    start_time: datetime

    season: UUID
    duration_ms: int

    blue_score: int
    red_score: int

    match_type: MatchType

    cluster: str
    region: Region
