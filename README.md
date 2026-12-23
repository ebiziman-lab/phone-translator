# Phone Translator

Making translation accessible to people without smartphones
or internet access through SMS.

## The Problem

Most translation applications require a smartphone or
internet connection, leaving many basic phone users behind.

## The Solution

A translation service that allows users to send a text
message and receive a translated response through SMS.

## First Version (MVP)

- Simulated SMS conversation in the terminal
- Kinyarwanda to English translation
- English to Kinyarwanda translation

## Technology

- Python
- SMS API (future integration)
- Meta NLLB-200-distilled-600M (experimental)
- Hugging Face Transformers
- PyTorch
- SentencePiece

## Project Status

Under development.
## Real translation

    pip install transformers torch sentencepiece
    python3 -m phone_translator --nllb

Without `--nllb`, the app uses a placeholder.
NLLB-200 is licensed for non-commercial use only.

## License Note

The planned NLLB-200 model is licensed under
CC-BY-NC 4.0 for non-commercial use.
## Known Limitations

### Translation Accuracy

The current experimental translation engine uses Meta's
NLLB-200-distilled-600M model to translate between English
and Kinyarwanda.

Preliminary testing on a few sentences, not yet reviewed by a
fluent speaker, suggests inaccuracies in agricultural and
commercial vocabulary.

| English input | Kinyarwanda output | Back-translation |
|---|---|---|
| Hello, how are you? | Muraho, urumva umeze ute? | Hello, how do you feel? |
| I need 50 kilograms of fertilizer. | Nkeneye ibinyampeke by'ibiti bigera kuri 50kg. | I need about 50 kg of grain of wood. |
| The price is 25,000 francs per bag. | Igiciro cy'icyo giceri ni amafranga 25.000 ku mufuka. | The price of the coin is 25,000 francs a pocket. |
| We cannot deliver before Friday. | Ntitushobora gutanga mbere y'umunsi wa gatanu. | We cannot give before the fifth day. |

Note: "umunsi wa gatanu" (literally "day five") likely means
Friday, so that row may be a back-translation artifact.

These preliminary results demonstrate the need for further
evaluation before real-world deployment. Back-translation alone
does not establish accuracy in either translation direction.

The current prototype should not be relied upon for actual
commercial transactions.

## Future Research and Improvements

- Develop a human-reviewed English–Kinyarwanda evaluation dataset.
- Investigate domain-specific agricultural terminology.
- Benchmark alternative multilingual translation models.
- Explore fine-tuning pretrained models using relevant bilingual data.
- Evaluate translation accuracy, inference speed and computational cost.
- Improve preservation of numerical values, units, dates and prices.
- Investigate affordable deployment strategies for low-resource settings.
- Add more languages once Kinyarwanda–English has been evaluated.

## Research Question

How reliably can multilingual machine translation models support
agricultural commerce in low-resource languages such as Kinyarwanda?