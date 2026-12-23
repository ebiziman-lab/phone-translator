import unittest

from phone_translator.__main__ import PHONES, build_service
from phone_translator.routing import Directory, Participant
from phone_translator.service import (
    Delivery, Reason, Rejection, TranslationService)
from phone_translator.sms import clean, count_segments
from phone_translator.translation import Language

FARMER, SUPPLIER = PHONES["farmer"], PHONES["supplier"]


class Stub:
    """Returns a fixed answer, or raises it, and records calls."""

    def __init__(self, answer):
        self.answer, self.calls = answer, []

    def translate(self, text, source, target):
        self.calls.append((text, source, target))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer


def service_with(answer):
    directory = Directory()
    directory.pair(Participant(FARMER, Language.KINYARWANDA),
                   Participant(SUPPLIER, Language.ENGLISH))
    stub = Stub(answer)
    return TranslationService(directory, stub), stub


class SmsTests(unittest.TestCase):
    def test_segment_boundaries(self):
        cases = {"": 0, "a" * 160: 1, "a" * 161: 2, "a" * 306: 2,
                 "a" * 307: 3, "€" * 80: 1, "€" * 81: 2,
                 "ə" * 70: 1, "ə" * 71: 2, "😀" * 35: 1, "😀" * 36: 2}
        for text, expected in cases.items():
            with self.subTest(length=len(text), first=text[:1]):
                self.assertEqual(count_segments(text), expected)

    def test_extended_character_is_not_split(self):
        self.assertEqual(count_segments("a" * 152 + "€" + "a" * 152), 3)

    def test_clean(self):
        self.assertEqual(clean("  n\u2019uko \n\t ejo\x00 "), "n'uko ejo")


class RoutingTests(unittest.TestCase):
    def test_bad_phone_number(self):
        for phone in ("", "0788", "+250 700", "farmer"):
            with self.subTest(phone=phone), self.assertRaises(ValueError):
                Participant(phone, Language.ENGLISH)

    def test_no_double_or_self_pairing(self):
        a = Participant("+250700000001", Language.ENGLISH)
        b = Participant("+250700000002", Language.ENGLISH)
        c = Participant("+250700000003", Language.ENGLISH)
        directory = Directory()
        with self.assertRaises(ValueError):
            directory.pair(a, a)
        directory.pair(a, b)
        with self.assertRaises(ValueError):
            directory.pair(c, a)
        self.assertIsNone(directory.route(c.phone))


class ServiceTests(unittest.TestCase):
    def test_both_directions(self):
        kin, eng = Language.KINYARWANDA, Language.ENGLISH
        for sender, receiver, source, target in (
                (FARMER, SUPPLIER, kin, eng), (SUPPLIER, FARMER, eng, kin)):
            service, stub = service_with("ok")
            self.assertEqual(service.handle(sender, " hi "),
                             Delivery(receiver, "ok", 1))
            self.assertEqual(stub.calls, [("hi", source, target)])

    def test_rejected_input_never_reaches_translator(self):
        cases = (("+10000000000", "hi", Reason.UNKNOWN_SENDER),
                 (FARMER, "   ", Reason.EMPTY),
                 (FARMER, "???", Reason.EMPTY),
                 (FARMER, "a" * 307, Reason.TOO_LONG))
        for sender, text, reason in cases:
            service, stub = service_with("ok")
            self.assertEqual(service.handle(sender, text), Rejection(reason))
            self.assertEqual(stub.calls, [])

    def test_number_only_is_passed_through(self):
        service, stub = service_with("ok")
        self.assertEqual(service.handle(SUPPLIER, "5,000").text, "5,000")
        self.assertEqual(stub.calls, [])

    def test_translator_failure_is_contained_and_not_leaked(self):
        service, _ = service_with(RuntimeError("secret message"))
        with self.assertLogs(level="ERROR") as logs:
            result = service.handle(FARMER, "secret message")
        self.assertEqual(result, Rejection(Reason.TRANSLATION_FAILED))
        self.assertNotIn("secret", "".join(logs.output))

    def test_empty_translation(self):
        service, _ = service_with("  ")
        self.assertEqual(service.handle(FARMER, "hi"),
                         Rejection(Reason.TRANSLATION_FAILED))

    def test_changed_number_is_flagged(self):
        service, _ = service_with("I need 50 bags")
        result = service.handle(FARMER, "Nkeneye imifuka 5")
        self.assertTrue(result.numbers_changed)
        self.assertIn("[?] Nkeneye imifuka 5", result.text)

    def test_runaway_translation_is_not_sent(self):
        service, _ = service_with("word " * 200)
        self.assertEqual(service.handle(FARMER, "hi"),
                         Rejection(Reason.TOO_LONG))

    def test_demo_wiring(self):
        self.assertIsInstance(build_service().handle(FARMER, "Muraho"), Delivery)
    def test_separator_style_is_not_a_change(self):
        service, _ = service_with("amafaranga 25.000")
        self.assertFalse(
            service.handle(SUPPLIER, "25,000 francs").numbers_changed)


if __name__ == "__main__":
    unittest.main()
