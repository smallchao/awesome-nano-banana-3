<div align="center">

<img src="assets/banner.jpg" alt="Awesome Nano Banana 3 Banner" width="100%" />

# 🍌 Awesome Nano Banana 3

**A curated showcase of the best prompts, layered workflows, editable SVGs, 8K masters, and open-source tools for Google's `gemini-nano-banana-3`.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-nano-banana-3?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-nano-banana-3/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-nano-banana-3?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-nano-banana-3/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

**English** | [**简体中文**](README_CN.md)

[🎨 Visual Gallery](#-featured-visual-gallery) • [🧩 Layer Decomposition](#-1-layer-decomposition--live2d-rigging) • [✒️ Editable SVG](#-2-layered-editable-svg--live-typography) • [💎 Native RGBA](#-3-native-alpha-transparency--gameui-assets) • [💻 API Recipes](#-quickstart-api-recipes) • [🛠️ Ecosystem](#️-ecosystem--open-source-tools) • [🤝 Submit Case](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)

</div>

---

## ✨ Why Nano Banana 3?

**Nano Banana 3** (`gemini-nano-banana-3`) is Google's next-generation multimodal image generation and editing model built on Gemini 3. Unlike traditional flat-raster image generators, it is engineered for **real production pipelines**:

| Capability | Nano Banana 3 (`gemini-nano-banana-3`) | Traditional AI Image Generators |
| :--- | :---: | :---: |
| **Layer Decomposition (3–6 Full-Canvas RGBA Layers)** | ✅ Native + Auto Inpainting | ❌ Flat image only |
| **Layered Editable SVG (`<text>` & `<g>` Nodes)** | ✅ Native (`SVG_LAYERING`) | ❌ Rasterized text |
| **Native Alpha Transparency (True 4-Channel RGBA)** | ✅ Clean glass, hair & shadows | ⚠️ Fragile post-cutout |
| **Precise Local Editing (Mask / Sketch / Annotation)** | ✅ Pixel-faithful preservation | ⚠️ Whole-image drift |
| **Style Tagging & Brand Consistency (`@style`)** | ✅ Lock characters, fonts & HEX | ⚠️ Prompt-lottery |
| **Native Master Resolution** | ✅ Up to **8K** direct output | ⚠️ 1K–2K + external upscaler |

> 💡 **Pro Tip:** All showcase prompts in this repo are also available in machine-readable JSON at [`cases/prompts.json`](cases/prompts.json) for programmatic testing and prompt pipelines!

---

## 🎨 Featured Visual Gallery

> *All featured preview visuals below were generated directly with Nano Banana 3. Click any case title to jump to its exact prompt and model settings.*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#case-01-4-layer-cyberpunk-ramen-stall-decomposition">
        <img src="assets/cases/01-layer-decomposition.jpg" alt="4-Layer Cyberpunk Ramen Stall Decomposition" width="100%" />
      </a>
      <br />
      <strong><a href="#case-01-4-layer-cyberpunk-ramen-stall-decomposition">01. 4-Layer Raster Decomposition</a></strong>
      <br />
      <sub>Full-canvas RGBA layers + auto-inpainted background plate</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-03-swiss-tech-conference-poster-with-live-text-nodes">
        <img src="assets/cases/02-editable-svg-poster.jpg" alt="Swiss Tech Conference Editable SVG Poster" width="100%" />
      </a>
      <br />
      <strong><a href="#case-03-swiss-tech-conference-poster-with-live-text-nodes">02. Live Editable SVG Poster</a></strong>
      <br />
      <sub>Structured <code>&lt;g&gt;</code> groups &amp; un-rasterized <code>&lt;text&gt;</code> nodes</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-05-isometric-3d-rpg-asset-pack-true-4-channel-rgba">
        <img src="assets/cases/03-alpha-isometric-assets.jpg" alt="Isometric RPG Assets with Native Alpha" width="100%" />
      </a>
      <br />
      <strong><a href="#case-05-isometric-3d-rpg-asset-pack-true-4-channel-rgba">03. Native RGBA Game Assets</a></strong>
      <br />
      <sub>True 4-channel alpha transparency for glass &amp; glow edges</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-07-botanical-serum-studio-hero-shot-with-caustics">
        <img src="assets/cases/04-ecommerce-product-studio.jpg" alt="Luxury Botanical Serum Product Photography" width="100%" />
      </a>
      <br />
      <strong><a href="#case-07-botanical-serum-studio-hero-shot-with-caustics">04. Luxury E-Commerce Studio Shot</a></strong>
      <br />
      <sub>Caustic lighting, contact shadows &amp; exact label fidelity</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-11-4-panel-cyberpunk-courier-sequential-storyboard">
        <img src="assets/cases/05-comic-storyboard-style.jpg" alt="4-Panel Cyberpunk Comic Storyboard" width="100%" />
      </a>
      <br />
      <strong><a href="#case-11-4-panel-cyberpunk-courier-sequential-storyboard">05. 4-Panel Comic Storyboard (@style)</a></strong>
      <br />
      <sub>Zero-drift character consistency across camera angles</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-13-8k-norwegian-fjord-cliffside-villa-master">
        <img src="assets/cases/06-8k-cinematic-architecture.jpg" alt="8K Norwegian Fjord Cliffside Villa" width="100%" />
      </a>
      <br />
      <strong><a href="#case-13-8k-norwegian-fjord-cliffside-villa-master">06. Native 8K Architectural Master</a></strong>
      <br />
      <sub>Medium-format optical realism at print-ready 8K</sub>
    </td>
  </tr>
</table>

---

## 🧩 1. Layer Decomposition & Live2D Rigging

Split flat scenes into 3–6 pixel-aligned full-canvas RGBA layers in a single pass—with obscured background areas automatically inpainted.

### Case 01: 4-Layer Cyberpunk Ramen Stall Decomposition
- **Settings:** `mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 2K` · `thinking_level: HIGH`
- **Runnable Script:** [`examples/layer_decomposition.py`](examples/layer_decomposition.py)
```text
Decompose this cyberpunk anime street ramen stall illustration into 4 separate full-canvas raster layers in back-to-front order, preserving exact canvas dimensions and pixel alignment across all layers:
- Layer 0: Opaque, cleanly inpainted rainy neon Tokyo alley background plate with all foreground subjects removed.
- Layer 1: Full-canvas transparent RGBA PNG isolating only the glowing wooden ramen cart.
- Layer 2: Full-canvas transparent RGBA PNG isolating only the anime chef character.
- Layer 3: Full-canvas transparent RGBA PNG isolating only the steaming ramen bowl and hanging neon sign.
Return each layer as a separate image in order from Layer 0 to Layer 3.
```

### Case 02: Live2D VTuber Character Rigging Parts Split
- **Settings:** `mode: Layer Decomposition` · `aspect_ratio: 3:4` · `image_size: 4K` · `@style anime_game_v2`
```text
Generate a front-facing bust-up anime VTuber character in @style anime_game_v2 and decompose into 5 pixel-registered transparent RGBA layers ready for Live2D rigging: Layer 0 back hair, Layer 1 torso and jacket, Layer 2 face base without eyes/mouth, Layer 3 separated left/right eyes with clean sclera and iris, Layer 4 front bangs and accessories. Ensure clean anti-aliased alpha edges and zero background bleed.
```

---

## ✒️ 2. Layered Editable SVG & Live Typography

Output real vector XML (`image/svg+xml`) with grouped `<g>` layers and live, un-rasterized `<text>` nodes editable in Figma, Illustrator, or code.

### Case 03: Swiss Tech Conference Poster with Live `<text>` Nodes
- **Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **Sample Output & Code:** [`examples/conference-poster.svg`](examples/conference-poster.svg) · [`examples/svg_layering.py`](examples/svg_layering.py)
```text
Generate a self-contained layered SVG design for a modern Swiss-style tech conference poster. Include a structured <g> group for the Bauhaus geometric background in matte charcoal, electric cyan (#00E5FF), and banana-gold (#FFD84D), a distinct vector emblem group, and live un-rasterized <text> nodes for the headline 'FUTURE HORIZONS 2026' and sub-headline 'THE ERA OF LAYERED AI'. Keep all typography editable in Figma and Illustrator.
```

### Case 04: Brand Promotional Banner with HEX Palette Lock
- **Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **Runnable Script:** [`examples/svg_layering.ts`](examples/svg_layering.ts)
```text
Create a minimalist specialty coffee brand promotional banner as an editable layered SVG. Preserve live <text> elements for 'ARTISAN ROAST' and 'Single Origin Espresso · Kyoto' while maintaining scene-aware soft drop shadows and subtle warm paper grain in a separate <g> background group. Brand palette: #1A1412, #D4A373, #FAF6F0.
```

---

## 💎 3. Native Alpha Transparency & Game/UI Assets

Skip brittle background-removal tools—generate true 4-channel RGBA PNGs natively, including semi-transparent glass, glow effects, and fine hair.

### Case 05: Isometric 3D RPG Asset Pack (True 4-Channel RGBA)
- **Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `background: transparent`
```text
Generate a stylized 3D isometric fantasy RPG glowing crystal health potion bottle on a native transparent RGBA background. Render physically plausible semi-transparent glass refraction, soft internal bioluminescent glow, and clean alpha edges without any halo or solid backdrop artifacts. Ready for direct Unity / Godot import.
```

### Case 06: Glassmorphic 3D UI Icon Set
- **Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `@style glassmorphism_ui`
```text
Create a frosted glassmorphic 3D cloud-sync app icon in @style glassmorphism_ui with native RGBA alpha transparency. Preserve smooth translucent frost opacity, subtle specular rim highlights, and zero background fill for immediate drop-in use on dark and light web interfaces.
```

---

## 🛍️ 4. E-Commerce & Commercial Product Photography

### Case 07: Botanical Serum Studio Hero Shot with Caustics
- **Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `@style luxury_editorial`
```text
Transform this reference skincare bottle into an ultra-photorealistic luxury e-commerce hero shot in @style luxury_editorial. Place the frosted-glass botanical serum bottle with brushed gold dropper on a wet travertine stone plinth, surrounded by soft caustic water ripples, warm golden-hour rim lighting, crisp contact shadows, and a delicate eucalyptus leaf shadow. Preserve exact bottle geometry and label typography.
```

### Case 08: Phone Snap to Multi-Angle Catalog Packshot
- **Settings:** `mode: Object Segmentation + Upscale` · `aspect_ratio: 4:5` · `image_size: 4K`
```text
Segment the sneaker from the casual phone photo, remove the cluttered room background cleanly, and place it on a seamless studio cyclorama (#F4F4F6) with natural softbox lighting and grounded contact shadow. Maintain 100% stitch, logo, and colorway fidelity.
```

---

## ✂️ 5. Precise Local Editing & Inpainting

### Case 09: Sketch-Annotated Interior Renovation
- **Settings:** `mode: Local Editing / Mask` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Using the red-masked region only, replace the outdated dark oak kitchen cabinets with matte sage green (#8A9A86) flat-panel cabinetry and brushed brass pulls. Keep the marble countertop, natural window daylight, floor reflections, and every unmasked pixel completely untouched.
```

### Case 10: Zero-Drift Virtual Try-On & Fabric Swap
- **Settings:** `mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Swap only the model's outerwear jacket to the uploaded heavyweight charcoal wool trench coat. Preserve exact facial identity, hair strands, hand pose, background street scene, and natural fabric drape shadows matching the overcast ambient lighting.
```

---

## 📖 6. Character Consistency & Comic Storyboards (`@style`)

### Case 11: 4-Panel Cyberpunk Courier Sequential Storyboard
- **Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `@style neon_anime_cel`
```text
Generate a 4-panel sequential anime comic storyboard in @style neon_anime_cel maintaining strict character consistency for a young female cyberpunk courier (short silver bob hair, yellow techwear jacket, glowing cyan visor): Panel 1 wide shot leaping across neon rooftops; Panel 2 close-up determined expression in rain; Panel 3 over-the-shoulder view holding a holographic package; Panel 4 dramatic low-angle landing on wet asphalt. Clean white gutters.
```

### Case 12: Brand Mascot 6-Way Expression & Pose Sheet
- **Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `@style flat_vector_brand`
```text
Using the reference mascot character in @style flat_vector_brand, generate a 3x2 pose and expression sheet (happy wave, deep thinking, celebrating with confetti, coding on laptop, surprised, sleeping) on a pure transparent RGBA background. Keep line weight, proportions, and HEX brand colors (#FFD84D, #1E293B) identical across all 6 poses.
```

---

## 🚀 7. 8K Master Upscaling & 3D Relighting

### Case 13: 8K Norwegian Fjord Cliffside Villa Master
- **Settings:** `mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
- **Runnable Script:** [`examples/upscale_8k.py`](examples/upscale_8k.py)
```text
Create a native 8K architectural photography master of a cantilevered brutalist concrete-and-glass cliffside villa overlooking a misty Norwegian fjord at blue hour. Warm 2700K interior lighting glowing through floor-to-ceiling glass, hyper-detailed wet basalt cliff textures, pine needles, and crystal-clear fjord reflections. Shot on Hasselblad medium format, zero oversharpening.
```

### Case 14: Depth + Normal Map Extraction for Interactive 3D Relighting
- **Settings:** `mode: Multi-Map Output` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
For the uploaded hero scene, generate pixel-aligned auxiliary maps: (1) 16-bit normalized depth map, (2) tangent-space surface normal map, and (3) clean albedo map with specular lighting neutralized, suitable for real-time WebGL 3D orbit and dynamic relighting (e.g., PlayBanana3 pipeline).
```

---

## 💻 Quickstart API Recipes

> ⚠️ **Important API Notes:** Nano Banana 3 (`gemini-nano-banana-3`) requires the **`v1beta`** API version, global endpoint, and an extended client timeout (**≥ 300s**) for SVG layering and multi-layer decomposition.

| Script | Language | What It Does |
| :--- | :--- | :--- |
| [`examples/svg_layering.py`](examples/svg_layering.py) | Python (`google-genai`) | Generates a live editable SVG (`<text>` + `<g>`) + PNG preview |
| [`examples/layer_decomposition.py`](examples/layer_decomposition.py) | Python (`google-genai`) | Splits a scene into 4 pixel-aligned RGBA PNG layers |
| [`examples/upscale_8k.py`](examples/upscale_8k.py) | Python (`google-genai`) | Upscales any local image to native 8K master resolution |
| [`examples/svg_layering.ts`](examples/svg_layering.ts) | TypeScript (`@google/genai`) | Node.js/TS workflow for `ImageTask.SVG_LAYERING` |
| [`examples/conference-poster.svg`](examples/conference-poster.svg) | SVG XML | Ready-to-inspect layered SVG with editable `<text>` nodes |

<details>
<summary><strong>⚡ 10-Second Python Quickstart (Click to expand)</strong></summary>

```bash
pip install google-genai
export GEMINI_API_KEY="your-api-key"
python examples/svg_layering.py
```

```python
from google import genai
from google.genai import types

client = genai.Client(http_options=types.HttpOptions(api_version="v1beta", timeout=300_000))
response = client.models.generate_content(
    model="gemini-nano-banana-3",
    contents="Minimalist sci-fi book cover with live editable title 'ORBIT ZERO'",
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(task=types.ImageTask.SVG_LAYERING, aspect_ratio="3:4", image_size="2K"),
    ),
)
```
</details>

---

## 🛠️ Ecosystem & Open-Source Tools

Curated community repositories, starter kits, and official resources around **Nano Banana 3**:

### Official Platforms
- [Google AI Studio](https://aistudio.google.com/) — Interactive playground for testing Nano Banana 3 prompts, masks, and exports.
- [Gemini API Documentation](https://ai.google.dev/gemini-api/docs) — Official SDK docs for `gemini-nano-banana-3`, `SVG_LAYERING`, and high-res outputs.
- [Google DeepMind](https://deepmind.google/) — Research overview and multimodal capabilities.

### Open-Source Tools & Community Repos
- [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) — Runnable TypeScript, Python, and REST starter code for layer extraction, editable SVGs, hard masks, and 8K upsampling.
- [xikhar/playbanana3](https://github.com/xikhar/playbanana3) — Interactive browser tool turning Nano Banana 3 depth, normal, segment, and layer maps into an orbitable, relightable 3D scene.
- [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) — Source-attributed prompt gallery covering editable SVG, masks, and transparent PNGs.
- [EvoLinkAI/Awesome-Nano-Banana-3-usecases-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library) — Curated workflows and agent skills including automated layer cutting and Live2D assets.
- [runblob/nano-banana-3](https://github.com/runblob/nano-banana-3) — Integration guides, API pricing notes, and FAQs.
- [Anil-matcha/Nano-Banana-3-API](https://github.com/Anil-matcha/Nano-Banana-3-API) — Python client and integration examples for text-to-image and image-editing pipelines.

---

## 🤝 Contributing

Have a killer Nano Banana 3 prompt, workflow, or open-source project?
- **No Git needed:** Submit via our [**1-Click Showcase Issue Form**](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)
- **PRs welcome:** Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and get credited right next to your showcase!

---

## 📈 Star History

<a href="https://star-history.com/#smallchao/awesome-nano-banana-3&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date" />
 </picture>
</a>

---

<div align="center">

### ⭐ If this collection sparked an idea or saved you hours, please give it a **Star**!

Maintained with 🍌 by [**@smallchao**](https://github.com/smallchao) · Follow for weekly AI creative workflows & open-source drops.

</div>
