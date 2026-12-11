"""
Nano Banana 3 — Native 8K Master Upscaling & Recomposition (Python)
Upscales an existing image to native 8K resolution while preserving
composition, aspect ratio, micro-textures, and lighting fidelity.

Usage:
    pip install google-genai pillow
    export GEMINI_API_KEY="your-paid-tier-api-key"
    python examples/upscale_8k.py path/to/input.png
"""

import sys
from pathlib import Path
from PIL import Image
from google import genai
from google.genai import types

MODEL_ID = "gemini-nano-banana-3"
OUTPUT_DIR = Path("outputs/upscale_8k")


def upscale_to_8k(input_image_path: str) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    source_img = Image.open(input_image_path)

    client = genai.Client(
        http_options=types.HttpOptions(
            api_version="v1beta",
            timeout=300_000,
        )
    )

    print(f"[Nano Banana 3] Upscaling '{input_image_path}' to native 8K master...")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=[
            source_img,
            (
                "Upscale this image to native 8K master resolution. Preserve exact "
                "composition, aspect ratio, color grading, and typography while enhancing "
                "fine architectural, material, and optical micro-details with crisp edge fidelity."
            ),
        ],
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(
                image_size="8K",
            ),
        ),
    )

    for idx, part in enumerate(response.candidates[0].content.parts):
        if part.inline_data and "image/png" in part.inline_data.mime_type:
            out_path = OUTPUT_DIR / f"master_8k_{idx}.png"
            out_path.write_bytes(part.inline_data.data)
            print(f"  -> Saved 8K Master: {out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python examples/upscale_8k.py <input_image_path>")
        sys.exit(1)
    upscale_to_8k(sys.argv[1])
