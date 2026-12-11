<div align="center">

<img src="assets/banner.jpg" alt="Awesome Nano Banana 3 Banner" width="100%" />

# 🍌 Awesome Nano Banana 3

**54+ curated prompts, RGBA layer decomposition workflows, live editable SVGs, 8K masters, and open-source tools for Google's `gemini-nano-banana-3`.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Cases](https://img.shields.io/badge/Curated_Cases-54+-FF6B6B?style=flat-square)](cases/prompts.json)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-nano-banana-3?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-nano-banana-3/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-nano-banana-3?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-nano-banana-3/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

**English** | [**简体中文**](README_CN.md)

[🎨 Visual Gallery](#-featured-visual-gallery) • [🗂️ 54 Cases Index](#️-case-library-index-54-curated-cases-across-9-categories) • [💻 API Recipes](#-quickstart-api-recipes) • [🛠️ Ecosystem](#️-ecosystem--open-source-tools) • [🤝 Submit Case](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)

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

> 💡 **Developer Bonus:** All **54 curated cases** are also exported as a clean, machine-readable JSON dataset at [`cases/prompts.json`](cases/prompts.json) for batch generation, benchmarks, and AI agent pipelines!

---

## 🎨 Featured Visual Gallery

> *All featured preview visuals below were generated directly with Nano Banana 3. Click any case title to jump to its exact prompt and model settings.*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#case-01">
        <img src="assets/cases/01-layer-decomposition.jpg" alt="4-Layer Cyberpunk Ramen Stall Decomposition" width="100%" />
      </a>
      <br />
      <strong><a href="#case-01">Case 01 · 4-Layer Raster Decomposition</a></strong>
      <br />
      <sub>Full-canvas RGBA layers + auto-inpainted background plate</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-07">
        <img src="assets/cases/02-editable-svg-poster.jpg" alt="Swiss Tech Conference Editable SVG Poster" width="100%" />
      </a>
      <br />
      <strong><a href="#case-07">Case 07 · Live Editable SVG Poster</a></strong>
      <br />
      <sub>Structured <code>&lt;g&gt;</code> groups &amp; un-rasterized <code>&lt;text&gt;</code> nodes</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-13">
        <img src="assets/cases/03-alpha-isometric-assets.jpg" alt="Isometric RPG Assets with Native Alpha" width="100%" />
      </a>
      <br />
      <strong><a href="#case-13">Case 13 · Native RGBA Game Assets</a></strong>
      <br />
      <sub>True 4-channel alpha transparency for glass &amp; glow edges</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-19">
        <img src="assets/cases/04-ecommerce-product-studio.jpg" alt="Luxury Botanical Serum Product Photography" width="100%" />
      </a>
      <br />
      <strong><a href="#case-19">Case 19 · Luxury E-Commerce Studio Shot</a></strong>
      <br />
      <sub>Caustic lighting, contact shadows &amp; exact label fidelity</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-31">
        <img src="assets/cases/05-comic-storyboard-style.jpg" alt="4-Panel Cyberpunk Comic Storyboard" width="100%" />
      </a>
      <br />
      <strong><a href="#case-31">Case 31 · 4-Panel Comic Storyboard (@style)</a></strong>
      <br />
      <sub>Zero-drift character consistency across camera angles</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-37">
        <img src="assets/cases/06-8k-cinematic-architecture.jpg" alt="8K Norwegian Fjord Cliffside Villa" width="100%" />
      </a>
      <br />
      <strong><a href="#case-37">Case 37 · Native 8K Architectural Master</a></strong>
      <br />
      <sub>Medium-format optical realism at print-ready 8K</sub>
    </td>
  </tr>
</table>

---

## 🗂️ Case Library Index (54 Curated Cases across 9 Categories)

| Category | Count | Focus |
| :--- | :---: | :--- |
| 🧩 **[1. Layer Decomposition & Live2D Rigging](#1-layer-decomposition)** | 6 cases | Split flat scenes into 3–6 pixel-aligned full-canvas RGBA layers in one pass, with obscured background areas automatically inpainted. |
| ✒️ **[2. Layered Editable SVG & Live Typography](#2-editable-svg)** | 6 cases | Output real vector XML (`image/svg+xml`) with grouped `<g>` layers and live, un-rasterized `<text>` nodes editable in Figma, Illustrator, or code. |
| 💎 **[3. Native Alpha Transparency & Game/UI Assets](#3-native-rgba)** | 6 cases | Skip brittle background-removal tools—generate true 4-channel RGBA PNGs natively, including semi-transparent glass, glow effects, and fine hair. |
| 🛍️ **[4. E-Commerce & Commercial Product Photography](#4-ecommerce-photography)** | 6 cases | Studio-grade commercial product shots with physically accurate caustics, contact shadows, and strict brand label fidelity. |
| ✂️ **[5. Precise Local Editing & Inpainting](#5-local-editing)** | 6 cases | Edit only masked, sketched, or annotated regions while keeping every unmasked pixel, lighting cue, and identity 100% locked. |
| 📖 **[6. Character Consistency & Comic Storyboards (@style)](#6-character-storyboards)** | 6 cases | Lock character identity, outfits, ink weight, and color palettes across sequential panels and multi-angle sheets using `@style` tags. |
| 🚀 **[7. 8K Master Upscaling & 3D Relighting](#7-8k-relighting)** | 6 cases | Direct 8K print-ready masters and pixel-aligned depth/normal/albedo maps for real-time WebGL 3D orbit and relighting. |
| 🎨 **[8. Brand Identity, Packaging & UI/UX Systems](#8-brand-ui-systems)** | 6 cases | Cohesive brand kits, 3D packaging mockups, magazine covers, and high-craft mobile/web UI screens with crisp typography. |
| 🔬 **[9. Science, Education & Technical Diagrams](#9-science-diagrams)** | 6 cases | Publication-ready engineering cutaways, clean editable SVG technical architecture diagrams, and anatomical/historical visuals. |

---

<a id="1-layer-decomposition"></a>
## 🧩 1. Layer Decomposition & Live2D Rigging (6 Cases)

Split flat scenes into 3–6 pixel-aligned full-canvas RGBA layers in one pass, with obscured background areas automatically inpainted.

<a id="case-01"></a>
<details open>
<summary><strong>Case 01: 4-Layer Cyberpunk Ramen Stall Decomposition</strong> &nbsp; <code>layer-decomposition</code> <code>rgba</code> <code>parallax</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 2K` · `thinking_level: HIGH`
- **Runnable Code:** [`examples/layer_decomposition.py`](examples/layer_decomposition.py)
```text
Decompose this cyberpunk anime street ramen stall illustration into 4 separate full-canvas raster layers in back-to-front order, preserving exact canvas dimensions and pixel alignment across all layers:
- Layer 0: Opaque, cleanly inpainted rainy neon Tokyo alley background plate with all foreground subjects removed.
- Layer 1: Full-canvas transparent RGBA PNG isolating only the glowing wooden ramen cart.
- Layer 2: Full-canvas transparent RGBA PNG isolating only the anime chef character.
- Layer 3: Full-canvas transparent RGBA PNG isolating only the steaming ramen bowl and hanging neon sign.
Return each layer as a separate image in order from Layer 0 to Layer 3.
```
</details>

<a id="case-02"></a>
<details>
<summary><strong>Case 02: Live2D VTuber Character Rigging Parts Split</strong> &nbsp; <code>live2d</code> <code>vtuber</code> <code>character-rigging</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 3:4` · `image_size: 4K` · `style: @style anime_game_v2`
```text
Generate a front-facing bust-up anime VTuber character in @style anime_game_v2 and decompose into 5 pixel-registered transparent RGBA layers ready for Live2D rigging: Layer 0 back hair, Layer 1 torso and jacket, Layer 2 face base without eyes/mouth, Layer 3 separated left/right eyes with clean sclera and iris, Layer 4 front bangs and accessories. Ensure clean anti-aliased alpha edges and zero background bleed.
```
</details>

<a id="case-03"></a>
<details>
<summary><strong>Case 03: 2.5D Web Hero Parallax Landscape Layers</strong> &nbsp; <code>parallax</code> <code>web-design</code> <code>landscape</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a misty twilight mountain valley illustration and decompose it into 5 full-canvas parallax layers for web scroll animation: Layer 0 starry twilight sky gradient, Layer 1 distant snow-capped mountain range, Layer 2 mid-ground pine forest ridge with mist, Layer 3 wooden suspension bridge and hiker silhouette, Layer 4 foreground silhouetted pine branches framing the edges. Inpaint all occluded mountain and sky regions cleanly.
```
</details>

<a id="case-04"></a>
<details>
<summary><strong>Case 04: Children's Storybook Depth-Separated Pop-Up Scene</strong> &nbsp; <code>storybook</code> <code>watercolor</code> <code>children-book</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 4:3` · `image_size: 2K` · `style: @style watercolor_storybook`
```text
Illustrate a cozy woodland fox reading by a mushroom lantern in @style watercolor_storybook and output 4 pixel-aligned layers: Layer 0 watercolor forest clearing backdrop, Layer 1 mossy tree trunk and glowing mushroom, Layer 2 the reading fox character with open book, Layer 3 floating fireflies and foreground ferns. Preserve soft watercolor paper texture across every transparent RGBA layer.
```
</details>

<a id="case-05"></a>
<details>
<summary><strong>Case 05: Anime Battle VFX & Character Motion Separation</strong> &nbsp; <code>vfx</code> <code>anime</code> <code>after-effects</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Decompose this dynamic anime sword-slash action scene into 4 layers for After Effects compositing: Layer 0 ruined stone arena background fully inpainted, Layer 1 atmospheric dust and debris behind the fighter, Layer 2 the swordsman character isolated with crisp alpha edges, Layer 3 glowing cyan lightning slash arc and foreground sparks on pure transparent RGBA.
```
</details>

<a id="case-06"></a>
<details>
<summary><strong>Case 06: Isometric Smart-Home Cutaway Floor-by-Floor Layers</strong> &nbsp; <code>isometric</code> <code>architecture</code> <code>cutaway</code></summary>

- **Recommended Settings:** `mode: Layer Decomposition` · `aspect_ratio: 1:1` · `image_size: 4K`
```text
Generate an isometric architectural cutaway of a modern two-story smart home and split into 4 pixel-aligned layers: Layer 0 isometric garden ground plot, Layer 1 ground-floor living room and kitchen interior, Layer 2 second-floor studio and bedroom, Layer 3 solar-panel glass roof and floating IoT sensor icons. Each upper layer must sit cleanly over the lower layers with transparent RGBA background.
```
</details>

---

<a id="2-editable-svg"></a>
## ✒️ 2. Layered Editable SVG & Live Typography (6 Cases)

Output real vector XML (`image/svg+xml`) with grouped `<g>` layers and live, un-rasterized `<text>` nodes editable in Figma, Illustrator, or code.

<a id="case-07"></a>
<details open>
<summary><strong>Case 07: Swiss Tech Conference Poster with Live <text> Nodes</strong> &nbsp; <code>svg</code> <code>editable-text</code> <code>poster</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K` · `output_mime: image/svg+xml`
- **Runnable Code:** [`examples/svg_layering.py`](examples/svg_layering.py)
```text
Generate a self-contained layered SVG design for a modern Swiss-style tech conference poster. Include a structured <g> group for the Bauhaus geometric background in matte charcoal, electric cyan (#00E5FF), and banana-gold (#FFD84D), a distinct vector emblem group, and live un-rasterized <text> nodes for the headline 'FUTURE HORIZONS 2026' and sub-headline 'THE ERA OF LAYERED AI'. Keep all typography editable in Figma and Illustrator.
```
</details>

<a id="case-08"></a>
<details>
<summary><strong>Case 08: Specialty Coffee Brand Banner with HEX Palette Lock</strong> &nbsp; <code>svg</code> <code>branding</code> <code>typography</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **Runnable Code:** [`examples/svg_layering.ts`](examples/svg_layering.ts)
```text
Create a minimalist specialty coffee brand promotional banner as an editable layered SVG. Preserve live <text> elements for 'ARTISAN ROAST' and 'Single Origin Espresso · Kyoto' while maintaining scene-aware soft drop shadows and subtle warm paper grain in a separate <g> background group. Brand palette: #1A1412, #D4A373, #FAF6F0.
```
</details>

<a id="case-09"></a>
<details>
<summary><strong>Case 09: Series-A SaaS Pitch Deck Hero Slide (Editable SVG)</strong> &nbsp; <code>pitch-deck</code> <code>slides</code> <code>svg</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a clean executive pitch-deck title slide as a layered SVG. Group 1: deep midnight-blue subtle mesh background (#0B1120). Group 2: sleek abstract ascending data-curve vector graphic in #38BDF8 and #818CF8. Group 3: live editable <text> nodes for title 'HYPERFLOW AI', subtitle 'Autonomous Revenue Operations · Series A', and footer 'CONFIDENTIAL · Q4 2026'.
```
</details>

<a id="case-10"></a>
<details>
<summary><strong>Case 10: Curved Craft-Beer Bottle Label with Scene-Aware Lighting</strong> &nbsp; <code>packaging</code> <code>curved-text</code> <code>svg</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Design a craft IPA bottle label wrapped naturally around an amber glass bottle, exporting a layered SVG where the brand title 'SOLAR HOPS IPA' and 'ABV 6.8% · SMALL BATCH' remain live editable <text> paths while preserving realistic cylindrical curvature, subtle condensation reflections, and ambient studio shadow layers.
```
</details>

<a id="case-11"></a>
<details>
<summary><strong>Case 11: Developer Changelog & Product Launch Social Card</strong> &nbsp; <code>opengraph</code> <code>social-card</code> <code>developer-marketing</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Create a GitHub OpenGraph social preview card (1280x640 aspect) as a layered editable SVG for an open-source release. Include a dark terminal-grid <g> background, glowing accent pill badge, vector logo mark, and live <text> nodes for 'v3.0 RELEASE', 'Zero-Config Edge Runtime', and 'github.com/your-org/project'.
```
</details>

<a id="case-12"></a>
<details>
<summary><strong>Case 12: Retro Vinyl Jazz Album Sleeve with Editable Tracklist</strong> &nbsp; <code>album-cover</code> <code>mid-century</code> <code>retro</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Generate a 1960s Blue Note-inspired mid-century modern jazz vinyl album cover as a layered SVG. Separate <g> groups for textured off-white sleeve paper, bold duotone teal-and-ochre geometric saxophone motif, and live <text> nodes for 'MIDNIGHT QUARTET', 'LIVE AT BLUE HARBOR', and musician credits.
```
</details>

---

<a id="3-native-rgba"></a>
## 💎 3. Native Alpha Transparency & Game/UI Assets (6 Cases)

Skip brittle background-removal tools—generate true 4-channel RGBA PNGs natively, including semi-transparent glass, glow effects, and fine hair.

<a id="case-13"></a>
<details open>
<summary><strong>Case 13: Isometric 3D RPG Asset Pack (True 4-Channel RGBA)</strong> &nbsp; <code>alpha-transparency</code> <code>rgba</code> <code>game-assets</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `background: transparent`
```text
Generate a stylized 3D isometric fantasy RPG glowing crystal health potion bottle on a native transparent RGBA background. Render physically plausible semi-transparent glass refraction, soft internal bioluminescent glow, and clean alpha edges without any halo or solid backdrop artifacts. Ready for direct Unity / Godot import.
```
</details>

<a id="case-14"></a>
<details>
<summary><strong>Case 14: Frosted Glassmorphic 3D App Icon Set</strong> &nbsp; <code>ui-icons</code> <code>glassmorphism</code> <code>transparent-png</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `style: @style glassmorphism_ui`
```text
Create a frosted glassmorphic 3D cloud-sync app icon in @style glassmorphism_ui with native RGBA alpha transparency. Preserve smooth translucent frost opacity, subtle specular rim highlights, and zero background fill for immediate drop-in use on dark and light web interfaces.
```
</details>

<a id="case-15"></a>
<details>
<summary><strong>Case 15: Die-Cut Holographic Kawaii Sticker Pack</strong> &nbsp; <code>stickers</code> <code>print-on-demand</code> <code>kawaii</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Generate a cute Shiba Inu astronaut holding a glowing banana star as a die-cut vinyl sticker with a crisp uniform white border and subtle holographic foil sheen on a 100% transparent RGBA background. Zero drop-shadow bleed outside the sticker edge, ready for print-on-demand cutting.
```
</details>

<a id="case-16"></a>
<details>
<summary><strong>Case 16: Semi-Transparent Crystal & Arcane Smoke VFX Sprite</strong> &nbsp; <code>vfx-sprite</code> <code>smoke</code> <code>alpha-gradient</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Render a swirling violet-and-cyan arcane energy vortex with delicate translucent smoke wisps and floating glowing runes on a pure native RGBA transparent background. Ensure smooth alpha-gradient falloff from opaque core to 0% opacity outer wisps for game engine additive/alpha blending.
```
</details>

<a id="case-17"></a>
<details>
<summary><strong>Case 17: Minimalist SaaS Empty-State Spot Illustration</strong> &nbsp; <code>saas-ui</code> <code>empty-state</code> <code>spot-illustration</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 4:3` · `image_size: 2K` · `style: @style editorial_line_art`
```text
Create a clean Notion/Linear-style editorial spot illustration of a tiny paper airplane flying out of an open folder in @style editorial_line_art, using #0F172A ink lines and #38BDF8 accent fill on a completely transparent RGBA background for seamless light/dark mode web embedding.
```
</details>

<a id="case-18"></a>
<details>
<summary><strong>Case 18: Modular 2D Platformer Floating Island Tile</strong> &nbsp; <code>2d-game</code> <code>platformer</code> <code>tileset</code></summary>

- **Recommended Settings:** `mode: Native Alpha RGBA` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a hand-painted Studio Ghibli-inspired floating grassy cliff island with hanging vines, mossy rocks, and a tiny wooden signpost on a native transparent RGBA background. Crisp silhouette edges suitable for direct import into Godot, Unity, or Unreal Paper2D.
```
</details>

---

<a id="4-ecommerce-photography"></a>
## 🛍️ 4. E-Commerce & Commercial Product Photography (6 Cases)

Studio-grade commercial product shots with physically accurate caustics, contact shadows, and strict brand label fidelity.

<a id="case-19"></a>
<details open>
<summary><strong>Case 19: Botanical Serum Studio Hero Shot with Caustics</strong> &nbsp; <code>ecommerce</code> <code>product-photography</code> <code>brand-consistency</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style luxury_editorial`
```text
Transform this reference skincare bottle into an ultra-photorealistic luxury e-commerce hero shot in @style luxury_editorial. Place the frosted-glass botanical serum bottle with brushed gold dropper on a wet travertine stone plinth, surrounded by soft caustic water ripples, warm golden-hour rim lighting, crisp contact shadows, and a delicate eucalyptus leaf shadow. Preserve exact bottle geometry and label typography.
```
</details>

<a id="case-20"></a>
<details>
<summary><strong>Case 20: Phone Snap to Multi-Angle Catalog Packshot</strong> &nbsp; <code>segmentation</code> <code>catalog</code> <code>packshot</code></summary>

- **Recommended Settings:** `mode: Object Segmentation + Upscale` · `aspect_ratio: 4:5` · `image_size: 4K`
```text
Segment the sneaker from the casual phone photo, remove the cluttered room background cleanly, and place it on a seamless studio cyclorama (#F4F4F6) with natural softbox lighting and grounded contact shadow. Maintain 100% stitch, logo, and colorway fidelity.
```
</details>

<a id="case-21"></a>
<details>
<summary><strong>Case 21: Flagship Smartwatch High-Speed Water Splash Macro</strong> &nbsp; <code>watch</code> <code>splash-photography</code> <code>macro</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Stage this titanium smartwatch floating mid-air surrounded by a frozen high-speed crystal-clear water splash against a moody matte-black studio backdrop. Crisp rim lighting accentuating the brushed titanium bezel, sapphire glass reflections, and glowing OLED watch face with zero text distortion.
```
</details>

<a id="case-22"></a>
<details>
<summary><strong>Case 22: Artisan Perfume Dramatic Sunbeam Shadow Play</strong> &nbsp; <code>perfume</code> <code>shadow-play</code> <code>refraction</code></summary>

- **Recommended Settings:** `aspect_ratio: 4:5` · `image_size: 4K` · `style: @style minimalist_studio`
```text
Place the uploaded glass perfume bottle on warm sandstone in @style minimalist_studio. Cast crisp diagonal Mediterranean afternoon sunlight through venetian blinds, creating rich amber liquid refraction caustics across the stone surface while keeping the embossed glass typography razor sharp.
```
</details>

<a id="case-23"></a>
<details>
<summary><strong>Case 23: Scandinavian Designer Armchair Living Room Staging</strong> &nbsp; <code>furniture</code> <code>interior-staging</code> <code>ecommerce</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Place this bouclé fabric lounge chair into a sunlit Copenhagen loft apartment with pale oak herringbone flooring, limewash plaster walls, a ceramic floor vase, and soft diffused north-window daylight. Match exact fabric weave texture, oak leg proportions, and floor contact shadows.
```
</details>

<a id="case-24"></a>
<details>
<summary><strong>Case 24: Specialty Espresso Pour-Over Lifestyle Flatlay</strong> &nbsp; <code>food-photography</code> <code>flatlay</code> <code>coffee</code></summary>

- **Recommended Settings:** `aspect_ratio: 1:1` · `image_size: 4K`
```text
Create an editorial overhead flatlay featuring the uploaded kraft coffee bean bag beside a matte-black gooseneck kettle, ceramic dripper with blooming coffee grounds, whole roasted beans, and linen napkin on dark slate. Warm morning side-light, natural film grain, exact bag label preservation.
```
</details>

---

<a id="5-local-editing"></a>
## ✂️ 5. Precise Local Editing & Inpainting (6 Cases)

Edit only masked, sketched, or annotated regions while keeping every unmasked pixel, lighting cue, and identity 100% locked.

<a id="case-25"></a>
<details open>
<summary><strong>Case 25: Sketch-Annotated Kitchen Cabinet Renovation</strong> &nbsp; <code>local-editing</code> <code>inpainting</code> <code>architecture</code></summary>

- **Recommended Settings:** `mode: Local Editing / Mask` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Using the red-masked region only, replace the outdated dark oak kitchen cabinets with matte sage green (#8A9A86) flat-panel cabinetry and brushed brass pulls. Keep the marble countertop, natural window daylight, floor reflections, and every unmasked pixel completely untouched.
```
</details>

<a id="case-26"></a>
<details>
<summary><strong>Case 26: Zero-Drift Virtual Try-On & Wool Coat Swap</strong> &nbsp; <code>virtual-try-on</code> <code>fashion</code> <code>local-editing</code></summary>

- **Recommended Settings:** `mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Swap only the model's outerwear jacket to the uploaded heavyweight charcoal wool trench coat. Preserve exact facial identity, hair strands, hand pose, background street scene, and natural fabric drape shadows matching the overcast ambient lighting.
```
</details>

<a id="case-27"></a>
<details>
<summary><strong>Case 27: E-Commerce Batch Colorway & Material Variant Generator</strong> &nbsp; <code>colorway</code> <code>material-swap</code> <code>industrial-design</code></summary>

- **Recommended Settings:** `mode: Local Editing` · `aspect_ratio: 1:1` · `image_size: 4K`
```text
Recolor only the anodized aluminum shell of the headphones to deep forest emerald (#1B4332) with champagne-gold hinge accents, while preserving the exact leather earcup texture, brushed-metal micro-reflections, background lighting, and studio shadow geometry.
```
</details>

<a id="case-28"></a>
<details>
<summary><strong>Case 28: Day-to-Snowy-Blue-Hour Seasonal Lighting Transform</strong> &nbsp; <code>relighting</code> <code>seasonal-swap</code> <code>architecture</code></summary>

- **Recommended Settings:** `mode: Local Editing / Relighting` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Keep the exact architectural structure, perspective, and street layout of this café storefront, but transform the midday summer scene into a cozy snowy winter blue-hour evening: add soft snow buildup on awnings, warm 2700K golden light glowing from inside the windows, and wet reflective cobblestones.
```
</details>

<a id="case-29"></a>
<details>
<summary><strong>Case 29: Portrait Eyewear & Accessory Precision Placement</strong> &nbsp; <code>eyewear</code> <code>portrait-editing</code> <code>virtual-try-on</code></summary>

- **Recommended Settings:** `mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Add the uploaded translucent tortoiseshell optical glasses onto the subject's face with accurate nose-bridge contact shadows and subtle window reflections on the lenses. Do not alter the subject's eyes, skin pores, hairstyle, expression, or background bokeh.
```
</details>

<a id="case-30"></a>
<details>
<summary><strong>Case 30: Real Estate Decluttering & Virtual Home Staging</strong> &nbsp; <code>real-estate</code> <code>decluttering</code> <code>virtual-staging</code></summary>

- **Recommended Settings:** `mode: Local Editing` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Remove all moving boxes, tangled cables, and temporary ladders from the floor of this empty living room, cleanly inpaint the oak floorboards, and stage a minimal linen sofa, walnut coffee table, and textured wool rug respecting the exact room perspective and window shadows.
```
</details>

---

<a id="6-character-storyboards"></a>
## 📖 6. Character Consistency & Comic Storyboards (@style) (6 Cases)

Lock character identity, outfits, ink weight, and color palettes across sequential panels and multi-angle sheets using `@style` tags.

<a id="case-31"></a>
<details open>
<summary><strong>Case 31: 4-Panel Cyberpunk Courier Sequential Storyboard</strong> &nbsp; <code>storyboard</code> <code>character-consistency</code> <code>comic</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style neon_anime_cel`
```text
Generate a 4-panel sequential anime comic storyboard in @style neon_anime_cel maintaining strict character consistency for a young female cyberpunk courier (short silver bob hair, yellow techwear jacket, glowing cyan visor): Panel 1 wide shot leaping across neon rooftops; Panel 2 close-up determined expression in rain; Panel 3 over-the-shoulder view holding a holographic package; Panel 4 dramatic low-angle landing on wet asphalt. Clean white gutters.
```
</details>

<a id="case-32"></a>
<details>
<summary><strong>Case 32: Brand Mascot 6-Way Expression & Pose Sheet</strong> &nbsp; <code>mascot</code> <code>character-sheet</code> <code>brand-identity</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style flat_vector_brand`
```text
Using the reference mascot character in @style flat_vector_brand, generate a 3x2 pose and expression sheet (happy wave, deep thinking, celebrating with confetti, coding on laptop, surprised, sleeping) on a pure transparent RGBA background. Keep line weight, proportions, and HEX brand colors (#FFD84D, #1E293B) identical across all 6 poses.
```
</details>

<a id="case-33"></a>
<details>
<summary><strong>Case 33: RPG Hero 3-View Orthographic Turnaround Sheet</strong> &nbsp; <code>turnaround</code> <code>concept-art</code> <code>3d-reference</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style fantasy_concept_art`
```text
Create a clean orthographic character turnaround sheet (front view, side profile, back view) in @style fantasy_concept_art for an armored elven ranger wearing an emerald cloak, leather pauldrons, and engraved bow quiver. Include a separate flat color-swatch strip at the bottom and neutral light-gray studio backdrop for 3D modeling reference.
```
</details>

<a id="case-34"></a>
<details>
<summary><strong>Case 34: Film Director 6-Frame Noir Cinematography Beat-Board</strong> &nbsp; <code>film-storyboard</code> <code>cinematography</code> <code>noir</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style neo_noir_cinema`
```text
Generate a 3x2 widescreen cinematic storyboard in @style neo_noir_cinema following the same trench-coated detective through a rainy 1940s train station: (1) establishing wide shot of steam locomotive, (2) low-angle footsteps in puddle, (3) medium shot lighting a match under fedora, (4) extreme close-up of pocket watch, (5) over-the-shoulder silhouette approaching, (6) dramatic high-angle standoff under streetlamp.
```
</details>

<a id="case-35"></a>
<details>
<summary><strong>Case 35: Vertical Webtoon Episode Action Sequence</strong> &nbsp; <code>webtoon</code> <code>manga</code> <code>vertical-comic</code></summary>

- **Recommended Settings:** `aspect_ratio: 9:16` · `image_size: 4K` · `style: @style webtoon_flat_color`
```text
Create a 3-beat vertical webtoon scroll strip in @style webtoon_flat_color featuring the reference martial-arts protagonist dodging a flying spear: top panel tense eye close-up with speed lines, middle panel mid-air acrobatic backflip, bottom panel dramatic dust-cloud landing. Leave clean white space for dialogue bubbles.
```
</details>

<a id="case-36"></a>
<details>
<summary><strong>Case 36: Children's Picture Book 4-Scene Adventure Continuity</strong> &nbsp; <code>picture-book</code> <code>gouache</code> <code>storytelling</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K` · `style: @style gouache_storybook`
```text
Illustrate 4 sequential scenes in @style gouache_storybook starring the same little girl in a red raincoat and her tiny yellow duckling: (1) jumping into a garden puddle, (2) sailing a paper boat down a stream, (3) sheltering under a giant sunflower, (4) smiling at a double rainbow. Keep face, raincoat buttons, and duckling size 100% consistent.
```
</details>

---

<a id="7-8k-relighting"></a>
## 🚀 7. 8K Master Upscaling & 3D Relighting (6 Cases)

Direct 8K print-ready masters and pixel-aligned depth/normal/albedo maps for real-time WebGL 3D orbit and relighting.

<a id="case-37"></a>
<details open>
<summary><strong>Case 37: 8K Norwegian Fjord Cliffside Villa Architectural Master</strong> &nbsp; <code>8k</code> <code>upscaling</code> <code>architecture</code></summary>

- **Recommended Settings:** `mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
- **Runnable Code:** [`examples/upscale_8k.py`](examples/upscale_8k.py)
```text
Create a native 8K architectural photography master of a cantilevered brutalist concrete-and-glass cliffside villa overlooking a misty Norwegian fjord at blue hour. Warm 2700K interior lighting glowing through floor-to-ceiling glass, hyper-detailed wet basalt cliff textures, pine needles, and crystal-clear fjord reflections. Shot on Hasselblad medium format, zero oversharpening.
```
</details>

<a id="case-38"></a>
<details>
<summary><strong>Case 38: Depth + Normal + Albedo Map Extraction for 3D Relighting</strong> &nbsp; <code>depth-map</code> <code>normal-map</code> <code>3d-relighting</code></summary>

- **Recommended Settings:** `mode: Multi-Map Output` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
For the uploaded hero scene, generate pixel-aligned auxiliary maps: (1) 16-bit normalized depth map, (2) tangent-space surface normal map, and (3) clean albedo map with specular lighting neutralized, suitable for real-time WebGL 3D orbit and dynamic relighting (e.g., PlayBanana3 pipeline).
```
</details>

<a id="case-39"></a>
<details>
<summary><strong>Case 39: 8K Macro Haute Horlogerie Tourbillon Movement</strong> &nbsp; <code>8k</code> <code>macro</code> <code>horology</code></summary>

- **Recommended Settings:** `mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
```text
Ultra-detailed native 8K macro studio photograph of an openworked Swiss mechanical tourbillon watch movement. Capture microscopic Côtes de Genève striping, blued steel screws, ruby jewels, brushed titanium bridges, and crisp specular highlights with shallow focus-stacked clarity.
```
</details>

<a id="case-40"></a>
<details>
<summary><strong>Case 40: 8K Golden-Hour Aerial Kyoto Pagoda & Autumn Maples</strong> &nbsp; <code>8k</code> <code>landscape</code> <code>aerial</code></summary>

- **Recommended Settings:** `mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
```text
Native 8K aerial landscape photograph of a five-story wooden Kyoto pagoda emerging from crimson autumn maple foliage at golden hour, soft mountain mist rolling across distant ridges, razor-sharp individual roof tiles and maple leaf clusters, natural Kodak Portra tonal roll-off.
```
</details>

<a id="case-41"></a>
<details>
<summary><strong>Case 41: Vintage 1970s Family Film Photo 8K Restoration</strong> &nbsp; <code>photo-restoration</code> <code>8k</code> <code>archival</code></summary>

- **Recommended Settings:** `mode: Upscale / Restore` · `aspect_ratio: 4:3` · `image_size: 8K`
```text
Restore this scratched, faded 1970s color print to native 8K archival quality. Remove dust, creases, and chemical color cast while preserving authentic 35mm film grain, natural skin texture, period clothing weave, and 100% original facial identity without plastic AI smoothing.
```
</details>

<a id="case-42"></a>
<details>
<summary><strong>Case 42: Museum-Grade Impasto Oil Painting 8K Brushwork Study</strong> &nbsp; <code>8k</code> <code>fine-art</code> <code>oil-painting</code></summary>

- **Recommended Settings:** `mode: Native 8K Master` · `aspect_ratio: 4:5` · `image_size: 8K`
```text
Create a native 8K fine-art reproduction of a dramatic stormy North Sea seascape painted in thick impasto oil on linen canvas. Resolve microscopic bristle ridges, palette-knife paint peaks, subtle craquelure, and raking gallery spotlight highlights across every brushstroke.
```
</details>

---

<a id="8-brand-ui-systems"></a>
## 🎨 8. Brand Identity, Packaging & UI/UX Systems (6 Cases)

Cohesive brand kits, 3D packaging mockups, magazine covers, and high-craft mobile/web UI screens with crisp typography.

<a id="case-43"></a>
<details open>
<summary><strong>Case 43: Complete Startup Brand Identity Board (Bento Layout)</strong> &nbsp; <code>brand-identity</code> <code>bento-grid</code> <code>vi-system</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Design a cohesive Bento-grid brand identity presentation board for an eco-robotics startup named 'VERDANT'. Include: minimalist geometric leaf-circuit logo mark, HEX color palette swatches (#0D2818, #4ADE80, #F8FAFC), typography hierarchy card, embossed business card mockup, and tote bag preview—all aligned on a crisp grid.
```
</details>

<a id="case-44"></a>
<details>
<summary><strong>Case 44: 3D Luxury Ceremonial Matcha Tin Packaging Mockup</strong> &nbsp; <code>packaging</code> <code>3d-mockup</code> <code>foil-stamping</code></summary>

- **Recommended Settings:** `aspect_ratio: 4:5` · `image_size: 4K`
```text
Render a photorealistic 3D packaging mockup of a cylindrical matte forest-green aluminum ceremonial matcha tin with debossed gold foil typography 'UJI FIRST HARVEST' and a minimalist washi-paper seal strip. Studio softbox lighting on pale travertine stone.
```
</details>

<a id="case-45"></a>
<details>
<summary><strong>Case 45: Dark-Mode AI Fintech Mobile App UI Showcase</strong> &nbsp; <code>ui-ux</code> <code>mobile-app</code> <code>fintech</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Showcase 3 sleek iPhone screens floating at subtle isometric angles displaying a dark-mode AI wealth management mobile app UI (#090D16 canvas, emerald #10B981 growth sparklines, glassmorphic portfolio cards, crisp Inter typography, clean bottom tab bar). Razor-sharp legible numbers and labels.
```
</details>

<a id="case-46"></a>
<details>
<summary><strong>Case 46: Architectural Digest-Style Editorial Magazine Cover</strong> &nbsp; <code>magazine-cover</code> <code>editorial</code> <code>typography</code></summary>

- **Recommended Settings:** `aspect_ratio: 3:4` · `image_size: 4K`
```text
Design a luxury architecture magazine cover featuring a sunlit minimalist concrete courtyard house in Kyoto. Bold serif masthead 'MONOLITH' partially layered behind the roofline for depth, crisp cover lines 'THE QUIET CONCRETE ISSUE · WINTER 2026', and minimal barcode corner.
```
</details>

<a id="case-47"></a>
<details>
<summary><strong>Case 47: Developer Conference Swag & Merch Kit Flatlay</strong> &nbsp; <code>merch</code> <code>event-branding</code> <code>flatlay</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a clean overhead studio flatlay of a cohesive tech conference merch kit for 'BANANA CONF 2026': woven black lanyard with holographic speaker badge, heavyweight oversized hoodie folded neatly, matte-black insulated tumbler, and die-cut laptop stickers—all sharing unified #FFD84D and #00E5FF brand graphics.
```
</details>

<a id="case-48"></a>
<details>
<summary><strong>Case 48: Artisanal Bistro Menu Layout with Watercolor Vignettes</strong> &nbsp; <code>menu-design</code> <code>editorial</code> <code>svg</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Design an elegant Parisian bistro dinner menu as a layered editable SVG on textured cotton cream paper (#FAF7F2). Pair classic serif live <text> sections ('ENTRÉES', 'PLATS PRINCIPAUX', 'DESSERTS') with delicate hand-drawn ink-and-watercolor illustrations of oysters, baguette, and wine glass.
```
</details>

---

<a id="9-science-diagrams"></a>
## 🔬 9. Science, Education & Technical Diagrams (6 Cases)

Publication-ready engineering cutaways, clean editable SVG technical architecture diagrams, and anatomical/historical visuals.

<a id="case-49"></a>
<details open>
<summary><strong>Case 49: Exploded Turbofan Jet Engine Engineering Cutaway</strong> &nbsp; <code>engineering</code> <code>cutaway</code> <code>technical-illustration</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a museum-grade isometric technical cutaway illustration of a modern high-bypass turbofan jet engine on a clean off-white drafting background. Clearly reveal fan blades, low/high-pressure compressors, combustion chamber with subtle thermal gradient, and turbine stages with crisp leader lines and clean legible callout labels.
```
</details>

<a id="case-50"></a>
<details>
<summary><strong>Case 50: Editable SVG Multimodal Transformer Architecture Diagram</strong> &nbsp; <code>architecture-diagram</code> <code>academic-paper</code> <code>svg</code></summary>

- **Recommended Settings:** `task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a publication-quality academic diagram of a Multimodal Vision-Language Transformer architecture as a layered editable SVG. Use color-coded rounded <g> blocks (Vision Encoder #38BDF8, Cross-Attention Fusion #A78BFA, Diffusion Layer Decoder #FBBF24), crisp directional arrows, and live editable <text> labels suitable for NeurIPS / CVPR papers.
```
</details>

<a id="case-51"></a>
<details>
<summary><strong>Case 51: Botanical Field-Guide Plate (Monstera Deliciosa)</strong> &nbsp; <code>botanical</code> <code>scientific-illustration</code> <code>vintage</code></summary>

- **Recommended Settings:** `aspect_ratio: 3:4` · `image_size: 4K`
```text
Illustrate a 19th-century scientific botanical field-guide plate of Monstera deliciosa on warm archival parchment. Show the full fenestrated leaf, cross-section of the spadix fruit, aerial root detail, and fine italic Latin binomial annotations in crisp copperplate ink and delicate watercolor wash.
```
</details>

<a id="case-52"></a>
<details>
<summary><strong>Case 52: Isometric Cloud Microservices & Edge Architecture Map</strong> &nbsp; <code>cloud-architecture</code> <code>isometric</code> <code>devops</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a crisp isometric 3D cloud infrastructure diagram on a dark slate canvas (#0F172A) illustrating Global CDN Edge Nodes -> API Gateway -> Kubernetes Cluster -> Vector Database + Object Storage, connected by glowing cyan data pathways with clean legible service labels.
```
</details>

<a id="case-53"></a>
<details>
<summary><strong>Case 53: Medical Textbook Human Heart Anatomical Cross-Section</strong> &nbsp; <code>medical</code> <code>anatomy</code> <code>textbook</code></summary>

- **Recommended Settings:** `aspect_ratio: 4:5` · `image_size: 4K`
```text
Render a clean, accurate medical-textbook anatomical cutaway illustration of the human heart showing oxygenated (crimson) and deoxygenated (cobalt) blood flow arrows through the four chambers, aorta, and valves on a pure white background with crisp leader lines and legible anatomical labels.
```
</details>

<a id="case-54"></a>
<details>
<summary><strong>Case 54: Historical Ancient Roman Bathhouse Architectural Cutaway</strong> &nbsp; <code>history</code> <code>archaeology</code> <code>cutaway</code></summary>

- **Recommended Settings:** `aspect_ratio: 16:9` · `image_size: 4K`
```text
Illustrate a richly detailed DK Eyewitness-style historical architectural cutaway of an ancient Roman thermae bathhouse, revealing the underground hypocaust heating furnace, vaulted caldarium steam hall, marble mosaic pools, and tiny period-accurate citizens, with warm sunlit clarity and neat numbered legend callouts.
```
</details>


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

### ⭐ If this 54+ case collection sparked an idea or saved you hours, please give it a **Star**!

Maintained with 🍌 by [**@smallchao**](https://github.com/smallchao) · Follow for weekly AI creative workflows & open-source drops.

</div>
