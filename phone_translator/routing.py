"""Who is talking to whom, keyed by phone number (in memory for now)."""

import re
from dataclasses import dataclass

from .translation import Language

_E164 = re.compile(r"\+[1-9][0-9]{6,14}")


@dataclass(frozen=True)
class Participant:
    phone: str
    language: Language

    def __post_init__(self) -> None:
        if not _E164.fullmatch(self.phone):
            raise ValueError("phone must be in E.164 form, e.g. +250700000000")


class Directory:
    """One partner per phone number."""

    def __init__(self) -> None:
        self._routes: dict[str, tuple[Participant, Participant]] = {}

    def pair(self, first: Participant, second: Participant) -> None:
        if first.phone == second.phone:
            raise ValueError("a participant cannot be paired with themselves")
        if first.phone in self._routes or second.phone in self._routes:
            raise ValueError("phone number is already in a conversation")
        self._routes[first.phone] = (first, second)
        self._routes[second.phone] = (second, first)

    def route(self, phone: str) -> tuple[Participant, Participant] | None:
        """Return (sender, receiver), or None for an unknown number."""
        return self._routes.get(phone)
