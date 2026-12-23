# Phone Translator

**Accessible, real-time language translation over standard SMS—built for basic phones without internet access.**

Most translation tools assume users own a smartphone and have reliable mobile data. **Phone Translator** bridges that gap by enabling two-way translation entirely through standard SMS text messages, starting with **English ↔ Kinyarwanda**.

---

## Vision & Real-World Use Case
Millions of people rely on basic feature phones for daily communication and trade. Phone Translator is designed to make cross-language communication accessible anywhere a cellular signal exists—with an initial focus on **agricultural commerce** (negotiating prices, ordering supplies, and coordinating deliveries).

---

## Development Roadmap

* **Phase 1: Core Engine & CLI Simulator (Current)**
  * Two-way English ↔ Kinyarwanda translation pipeline in Python
  * Interactive terminal-based SMS conversation simulator
  * Neural machine translation integration via Meta's `NLLB-200-distilled-600M`
  * Baseline domain accuracy benchmarking & error analysis
* **Phase 2: Domain Accuracy & Model Optimization (Next)**
  * Curate a human-verified English–Kinyarwanda agricultural & commercial dataset
  * Fine-tune / evaluate models for domain vocabulary, numbers, currencies, and dates
  * Optimize inference latency and memory footprint for low-resource deployment
* **Phase 3: Live SMS Gateway & Multi-Language Expansion**
  * Integrate production SMS API (e.g., Africa's Talking / Twilio) for live carrier routing
  * Expand language support beyond English and Kinyarwanda

---

##  Tech Stack
* **Core:** Python 3
* **NLP / ML:** PyTorch, Hugging Face `transformers`, `SentencePiece`, Meta `NLLB-200-distilled-600M`
* **Planned Infrastructure:** SMS Gateway API (Africa's Talking / Twilio)

---

## ⚡ Quick Start

### 1. Clone and install dependencies
```bash
git clone https://github.com
cd YOUR-REPO-NAME
pip install transformers torch sentencepiece
```

### 2. Run the SMS Simulator
**With Neural Translation (`NLLB-200`):**
```bash
python3 -m phone_translator --nllb
```

**Fast UI/Flow Mode (mock translation without downloading model weights):**
```bash
python3 -m phone_translator
```

---

## Current Benchmarks & Known Challenges
To prepare the engine for real commercial traffic, early versions are being tested on everyday greetings and agricultural trade phrases. 

| English Input | Kinyarwanda Output | Back-Translation | Status |
| :--- | :--- | :--- | :--- |
| Hello, how are you? | Muraho, urumva umeze ute? | Hello, how do you feel? |  Accurate |
| We cannot deliver before Friday. | Ntitushobora gutanga mbere y'umunsi wa gatanu. | We cannot give before the fifth day. | Date phrasing artifact |
| I need 50 kilograms of fertilizer. | Nkeneye ibinyampeke by'ibiti bigera kuri 50kg. | I need about 50 kg of grain of wood. | 🔧 Needs domain fine-tuning |
| The price is 25,000 francs per bag. | Igiciro cy'icyo giceri ni amafranga 25.000 ku mufuka. | The price of the coin is 25,000 francs a pocket. | 🔧 Needs domain fine-tuning |

### Current Focus Areas
* **Domain Vocabulary:** General-purpose models struggle with specialized agricultural and trade terms (e.g., *fertilizer*, *bag/sack*). Fine-tuning and terminology glossaries are actively planned in Phase 2.
* **Commercial Licensing Path:** The current baseline model (`NLLB-200`) is licensed under `CC-BY-NC 4.0` (non-commercial). Production deployment will transition to a commercially licensed or custom-trained model.
* **Safety Guardrail:** While accuracy improvements are underway, this build is not yet cleared for live financial or commercial transactions.

---

## Core Research & Engineering Question
> *How reliably can multilingual machine translation models support agricultural commerce in low-resource languages such as Kinyarwanda over constrained channels like SMS?*
