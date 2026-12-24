#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("Match",)

from typing import NamedTuple
from uuid import UUID
from datetime import datetime

from tagged_enum import TaggedEnum

from .Region import Region
from .Player import Player


class Match(NamedTuple):
    match_id: UUID
    players: list[tuple[UUID, Player.MatchDetails]]

    red_score: int
    blue_score: int

    start_time: datetime
    map: str
    season: UUID
    duration_ms: int

    cluster: str
    region: Region
