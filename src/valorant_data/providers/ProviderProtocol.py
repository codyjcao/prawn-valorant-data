#!/usr/bin/env python
# -*- coding: utf-8 -*-

from typing import Protocol
from uuid import UUID

from valorant_data.models import PlayerPerformance, MatchDetails


class MatchProvider(Protocol):
    class Match:
        players: tuple[PlayerPerformance, ...]
        details: MatchDetails

    async def get_matches(self, puuid: UUID) -> list[Match]:
        ...