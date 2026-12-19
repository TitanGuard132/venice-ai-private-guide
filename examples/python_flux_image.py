"""
Venice AI Private Image Generation (Flux) via OpenAI-Compatible Endpoint
Claim $10 free Pro & API credits: https://venice.ai/chat?ref=BP-eH2
"""
import base64
import os
from pathlib import Path
from openai import OpenAI

def generate_image(prompt: str, out_file: str = "venice_output.png") -> Path:
    api_key = os.getenv("VENICE_API_KEY")
    if not api_key:
        raise RuntimeError("Set VENICE_API_KEY in your environment first.")

    client = OpenAI(api_key=api_key, base_url="https://api.venice.ai/api/v1")
    resp = client.images.generate(
        model=os.getenv("VENICE_IMAGE_MODEL", "fluently-xl"),
        prompt=prompt,
        size="1024x1024",
        response_format="b64_json",
    )
    out_path = Path(out_file)
    out_path.write_bytes(base64.b64decode(resp.data[0].b64_json))
    return out_path

if __name__ == "__main__":
    saved = generate_image("Minimalist dark-mode privacy vault emblem, crisp vector style")
    print(f"Saved private image to {saved.resolve()}")