"""Translation using Meta's NLLB-200 (non-commercial license)."""

from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from .translation import Language

MODEL = "facebook/nllb-200-distilled-600M"


class NllbTranslator:
    def __init__(self) -> None:  # loads the model once
        self._tokenizer = AutoTokenizer.from_pretrained(MODEL)
        self._model = AutoModelForSeq2SeqLM.from_pretrained(MODEL)

    def translate(self, text: str, source: Language, target: Language) -> str:
        self._tokenizer.src_lang = source.value
        inputs = self._tokenizer(text, return_tensors="pt")
        output = self._model.generate(
            **inputs,
            forced_bos_token_id=self._tokenizer.convert_tokens_to_ids(target.value),
            max_new_tokens=256,
        )
        return self._tokenizer.batch_decode(output, skip_special_tokens=True)[0]