#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("IdProvider",)

from typing import Protocol
from uuid import UUID


class IdProvider(Protocol):
    async def get_puuid(self, name: str, tag: str) -> UUID: ...

    async def get_riot_id(self, puuid: UUID) -> tuple[str, str]: ...