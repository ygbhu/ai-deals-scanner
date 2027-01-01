"""AI Deals Scanner.

Open-source scanner that collects public AI deals and free-credit offers
and uses an LLM API to summarize them into a concise digest.
Set LLM_API_KEY to enable summarization; without it, raw offers print.
"""
import os

SOURCES = [
    {"name": "Example AI Provider", "url": "https://example.com/credits", "offer": "Free trial credits for new developers"},
]

def fetch_offers(sources=SOURCES):
    return list(sources)

def summarize_with_llm(offers):
    if not os.environ.get("LLM_API_KEY"):
        return "\n".join(f"- {o['name']}: {o['offer']} ({o['url']})" for o in offers)
    raise NotImplementedError("Wire up your OpenAI-compatible LLM API client here")

def main():
    print(summarize_with_llm(fetch_offers()))

if __name__ == "__main__":
    main()
