"""
Nano Banana 3 — Full-Canvas Raster Layer Decomposition Example (Python)
Splits a single scene into pixel-aligned back-to-front RGBA PNG layers
with automatic background inpainting behind foreground subjects.

Usage:
    pip install google-genai
    export GEMINI_API_KEY="your-paid-tier-api-key"
    python examples/layer_decomposition.py
"""

from pathlib import Path
from google import genai
from google.genai import types

MODEL_ID = "gemini-nano-banana-3"
OUTPUT_DIR = Path("outputs/layers")


def decompose_scene_into_layers(prompt: str, aspect_ratio: str = "16:9", image_size: str = "2K") -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    client = genai.Client(
        http_options=types.HttpOptions(
            api_version="v1beta",
            timeout=300_000,
        )
    )

    print(f"[Nano Banana 3] Generating & decomposing scene into RGBA layers ({image_size})...")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(
                aspect_ratio=aspect_ratio,
                image_size=image_size,
            ),
        ),
    )

    layer_idx = 0
    for candidate in response.candidates:
        for part in candidate.content.parts:
            if part.inline_data and "image/png" in part.inline_data.mime_type:
                out_path = OUTPUT_DIR / f"layer_{layer_idx}_rgba.png"
                out_path.write_bytes(part.inline_data.data)
                print(f"  -> Saved Layer {layer_idx}: {out_path}")
                layer_idx += 1

    print(f"Done! Extracted {layer_idx} pixel-aligned RGBA layer(s).")


if __name__ == "__main__":
    PROMPT = (
        "Create a cyberpunk anime street ramen stall at night and decompose it into "
        "4 separate full-canvas raster layers in back-to-front order, preserving exact "
        "canvas dimensions and pixel alignment across all layers:\n"
        "- Layer 0: Opaque, cleanly inpainted rainy neon Tokyo alley background plate with all foreground removed.\n"
        "- Layer 1: Transparent RGBA PNG isolating only the wooden glowing ramen cart.\n"
        "- Layer 2: Transparent RGBA PNG isolating only the anime chef character.\n"
        "- Layer 3: Transparent RGBA PNG isolating only the steaming ramen bowl and hanging neon sign.\n"
        "Return each layer as a separate image in order from Layer 0 to Layer 3."
    )
    decompose_scene_into_layers(PROMPT)
