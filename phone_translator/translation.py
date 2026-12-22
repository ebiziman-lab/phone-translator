"""The translation boundary. A real model only has to satisfy ``Translator``."""

from enum import Enum
from typing import Protocol


class Language(Enum):
    """Supported languages, identified by their NLLB codes."""

    KINYARWANDA = "kin_Latn"
    ENGLISH = "eng_Latn"


class Translator(Protocol):
    def translate(self, text: str, source: Language, target: Language) -> str:
        """Return ``text`` translated, or raise an exception on failure."""
        ...


class PlaceholderTranslator:
    """Labels the direction instead of translating."""

    def translate(self, text: str, source: Language, target: Language) -> str:
        return f"<{source.value}>{target.value}> {text}"
