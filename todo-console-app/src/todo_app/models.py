from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Domain model for a Todo task."""

    id: int
    title: str
    description: str = ""
    completed: bool = False
