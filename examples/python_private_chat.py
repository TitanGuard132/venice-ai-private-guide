"""
Venice AI Drop-In Private OpenAI-Compatible Python Starter (Zero Data Retention)
Claim $10 free Pro & API credits via Give $10, Get $10: https://venice.ai/chat?ref=BP-eH2
(Upfront disclosure: disclosed personal referral link; credits awarded upon Pro upgrade.)
"""
import os
from openai import OpenAI

def main() -> None:
    api_key = os.getenv("VENICE_API_KEY")
    if not api_key:
        raise RuntimeError("Set VENICE_API_KEY in your environment first.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.venice.ai/api/v1",
    )

    stream = client.chat.completions.create(
        model=os.getenv("VENICE_MODEL", "llama-3.3-70b"),
        messages=[
            {"role": "system", "content": "You are a concise, privacy-respecting technical assistant."},
            {"role": "user", "content": "Summarize 3 security best practices for storing API keys locally."},
        ],
        stream=True,
        extra_body={
            "venice_parameters": {
                "include_venice_system_prompt": False,
                "enable_web_search": "auto",
            }
        },
    )

    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
    print()

if __name__ == "__main__":
    main()