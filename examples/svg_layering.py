"""
Nano Banana 3 — Layered Editable SVG Example (Python)
Generates a self-contained SVG with live <text> nodes and <g> vector groups
alongside a flattened PNG preview using the Google Gen AI SDK (v1beta).

Usage:
    pip install google-genai
    export GEMINI_API_KEY="your-paid-tier-api-key"
    python examples/svg_layering.py
"""

from pathlib import Path
from google import genai
from google.genai import types

MODEL_ID = "gemini-nano-banana-3"
OUTPUT_DIR = Path("outputs/svg_layering")


def generate_editable_svg(prompt: str, aspect_ratio: str = "3:4", image_size: str = "2K") -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Nano Banana 3 requires v1beta and an extended timeout (>= 300s) for layered vector tasks
    client = genai.Client(
        http_options=types.HttpOptions(
            api_version="v1beta",
            timeout=300_000,
        )
    )

    print(f"[Nano Banana 3] Requesting layered editable SVG ({aspect_ratio}, {image_size})...")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(
                task=types.ImageTask.SVG_LAYERING,
                aspect_ratio=aspect_ratio,
                image_size=image_size,
            ),
        ),
    )

    saved_files = []
    for idx, part in enumerate(response.candidates[0].content.parts):
        if not part.inline_data:
            continue
        mime = part.inline_data.mime_type
        data = part.inline_data.data

        if "svg+xml" in mime:
            out_path = OUTPUT_DIR / f"poster_editable_{idx}.svg"
        elif "image/png" in mime:
            out_path = OUTPUT_DIR / f"poster_preview_{idx}.png"
        else:
            continue

        out_path.write_bytes(data)
        saved_files.append(out_path)
        print(f"  -> Saved: {out_path}")

    print(f"Done! Generated {len(saved_files)} file(s).")


if __name__ == "__main__":
    PROMPT = (
        "Design a modern Swiss-style tech conference poster as a self-contained layered SVG. "
        "Include a structured <g> group for the Bauhaus geometric background in matte charcoal, "
        "electric cyan (#00E5FF), and banana-gold (#FFD84D), a distinct vector emblem group, "
        "and live un-rasterized <text> nodes for the headline 'FUTURE HORIZONS 2026' and "
        "sub-headline 'THE ERA OF LAYERED AI'."
    )
    generate_editable_svg(PROMPT)
