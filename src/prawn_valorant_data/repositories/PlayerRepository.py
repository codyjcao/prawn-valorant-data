#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("PlayerRepository",)

from typing import Protocol

from uuid import UUID

from valorant_data.models import Player


class PlayerRepository(Protocol):
    async def register_player(
        self, 
        player: Player,
        backfill_matches: bool
    ) -> None: ...

    async def get_player_by_puuid(self, player_id: UUID) -> Player | None: ...

    async def get_player_by_name(
        self,
        username: str,
        tag: str
    ) -> Player | None:
        ...
