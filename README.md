# ai-deals-scanner
Open-source AI deals and credits scanner that uses an LLM API to summarize free AI credits and offers.

## What it does

AI Deals Scanner collects public AI deals, free trials, and free-credit offers from AI providers, then uses an LLM API (OpenAI-compatible) to summarize each offer: credit amount, eligibility, limits, and expiry. The goal is a concise, regularly updated digest that helps developers find free AI credits without checking dozens of pricing pages.

## Usage

```bash
python main.py
```

Set `LLM_API_KEY` (and optionally `LLM_API_BASE` / `LLM_MODEL`) to enable LLM summarization. Without a key, the scanner prints the raw offers it found.

## Status

Early stub: source fetching and the LLM client are being wired up in `main.py`.

## License

MIT
