#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("MatchRepository",)

from typing import Protocol

from uuid import UUID

from prawn_valorant_data.models import Match, Player


class MatchRepository(Protocol):
    async def upsert_match(self, match_id: UUID) -> None: ...

    async def get_match(self, match_id: UUID) -> Match: ...

    async def list_matches_by_player(self, player_id: UUID) -> list[Match]: ...

    async def get_match_performance(
        self, 
        player_id: UUID, 
        match_id: UUID
    ) -> Player.MatchDetails:
        ...
