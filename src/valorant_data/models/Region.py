#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("Region",)

from enum import Enum, auto


class Region(str, Enum):
    NA = auto()
    EU = auto()
    AP = auto()
    LATAM = auto()
    KR = auto()
    BR = auto()
