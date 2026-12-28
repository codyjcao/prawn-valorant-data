#!/usr/bin/env python
# -*- coding: utf-8 -*-

__all__ = ("Team",)

from tagged_enum import TaggedEnum


class Team(TaggedEnum):
    RED = None
    BLUE = None
    OTHER = str
