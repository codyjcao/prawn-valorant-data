#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("RegisteredPlayer",)

from uuid import UUID
from enum import Enum, auto

from datetime import datetime

from pydantic import BaseModel


class RegisteredPlayer(BaseModel):
    class Platform(Enum):
        PC = auto()
        CONSOLE = auto()

    player_id: UUID
    riot_name: str
    riot_tag: str
    platform: Platform = Platform.PC
    tracking_enabled: bool = True

    started_tracking_at: datetime
    last_update_at: datetime
