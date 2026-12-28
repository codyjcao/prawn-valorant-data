#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("MatchProvider",)

from typing import Protocol
from uuid import UUID

from prawn_valorant_data.models import Match, Region


class MatchProvider(Protocol):
    async def get_matches(
        self,
        puuid: UUID,
        region: Region,
        size: int = 10,
        start: int = 0,
    ) -> list[Match]:
        ...
