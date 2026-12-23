"""Core flow: route, validate, translate, check. Sends nothing itself."""

import logging
import re
from collections import Counter
from dataclasses import dataclass
from enum import Enum

from .routing import Directory
from .sms import clean, count_segments
from .translation import Translator

MAX_INPUT_SEGMENTS = 2
MAX_OUTPUT_SEGMENTS = 3
_NUMBER = re.compile(r"\d+(?:[.,]\d+)*")

log = logging.getLogger(__name__)
def _numbers(text: str) -> Counter:
    """Count the numbers in text, ignoring thousands separators."""
    return Counter(re.sub(r"[.,](?=\d{3}(?!\d))", "", number)
                   for number in _NUMBER.findall(text))


class Reason(Enum):
    UNKNOWN_SENDER = "This number is not registered."
    EMPTY = "The message has no words or numbers."
    TOO_LONG = "The message is too long. Please send a shorter one."
    TRANSLATION_FAILED = "The message could not be translated and was not sent."


@dataclass(frozen=True)
class Delivery:
    """A message that is ready to send."""

    to: str
    text: str
    segments: int
    numbers_changed: bool = False


@dataclass(frozen=True)
class Rejection:
    """Nothing is delivered to the other participant."""

    reason: Reason


class TranslationService:
    def __init__(self, directory: Directory, translator: Translator) -> None:
        self._directory = directory
        self._translator = translator

    def handle(self, sender_phone: str, text: str) -> Delivery | Rejection:
        route = self._directory.route(sender_phone)
        if route is None:
            return Rejection(Reason.UNKNOWN_SENDER)
        sender, receiver = route

        original = clean(text)
        if not any(c.isalnum() for c in original):
            return Rejection(Reason.EMPTY)
        if count_segments(original) > MAX_INPUT_SEGMENTS:
            return Rejection(Reason.TOO_LONG)

        if not any(c.isalpha() for c in original):
            translated = original  # "5000" needs no translation
        else:
            try:
                translated = clean(self._translator.translate(
                    original, sender.language, receiver.language))
            except Exception as error:
                # Log the type only: error messages can contain message text.
                log.error("translation failed: %s", type(error).__name__)
                return Rejection(Reason.TRANSLATION_FAILED)
            if not translated:
                return Rejection(Reason.TRANSLATION_FAILED)

        changed = _numbers(original) != _numbers(translated)
        if changed:  # show the original so the reader can check the figures
            translated = f"{translated}\n[?] {original}"

        segments = count_segments(translated)
        if segments > MAX_OUTPUT_SEGMENTS:
            return Rejection(Reason.TOO_LONG)
        return Delivery(receiver.phone, translated, segments, changed)
