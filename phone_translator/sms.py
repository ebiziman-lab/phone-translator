"""SMS text rules: cleaning and segment counting. No routing or translation."""

import unicodedata

_GSM_BASIC = frozenset(
    "@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?"
    "¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà"
)
_GSM_EXTENDED = frozenset("^{}\\[~]|€\f")  # each costs two units

# Phones often "autocorrect" to characters that force the costlier encoding.
_PLAIN = str.maketrans({
    "\u2018": "'", "\u2019": "'", "\u02bc": "'",
    "\u201c": '"', "\u201d": '"',
    "\u2013": "-", "\u2014": "-", "\u2026": "...",
})


def clean(text: str) -> str:
    """Normalise punctuation and whitespace and drop control characters."""
    text = unicodedata.normalize("NFC", text).translate(_PLAIN)
    text = " ".join(text.split())
    return "".join(c for c in text if unicodedata.category(c) not in ("Cc", "Cs"))


def count_segments(text: str) -> int:
    """Return how many SMS segments are needed to send ``text``."""
    if all(c in _GSM_BASIC or c in _GSM_EXTENDED for c in text):
        sizes = [2 if c in _GSM_EXTENDED else 1 for c in text]
        single, multi = 160, 153
    else:  # UCS-2: count UTF-16 code units
        sizes = [len(c.encode("utf-16-le")) // 2 for c in text]
        single, multi = 70, 67

    if sum(sizes) <= single:
        return 1 if sizes else 0

    segments, used = 1, 0
    for size in sizes:  # a two-unit character is never split
        if used + size > multi:
            segments, used = segments + 1, 0
        used += size
    return segments
