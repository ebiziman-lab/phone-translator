"""Terminal simulation: python -m phone_translator"""

from .routing import Directory, Participant
from .service import Rejection, TranslationService
from .translation import Language, PlaceholderTranslator

PHONES = {"farmer": "+250700000001", "supplier": "+250700000002"}  # made up


def build_service() -> TranslationService:
    directory = Directory()
    directory.pair(
        Participant(PHONES["farmer"], Language.KINYARWANDA),
        Participant(PHONES["supplier"], Language.ENGLISH),
    )
    return TranslationService(directory, PlaceholderTranslator())


def main() -> None:
    service = build_service()
    print("Simulated SMS chat. Type 'quit' or press Ctrl+C to stop.")
    try:
        while (name := input("\nSender (farmer/supplier): ").strip().lower()) != "quit":
            result = service.handle(PHONES.get(name, ""), input("Message: "))
            if isinstance(result, Rejection):
                print(f"Not sent: {result.reason.value}")
            else:
                print(f"To {result.to} ({result.segments} SMS): {result.text}")
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
