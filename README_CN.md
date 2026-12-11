<div align="center">

<img src="assets/banner.jpg" alt="Awesome Nano Banana 3 Banner" width="100%" />

# 🍌 Awesome Nano Banana 3

**全网精选 54+ Google `gemini-nano-banana-3` 高质量案例、提示词、图层分解、可编辑 SVG、8K 工作流与开源生态合集**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Cases](https://img.shields.io/badge/精选案例-54+-FF6B6B?style=flat-square)](cases/prompts.json)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-nano-banana-3?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-nano-banana-3/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-nano-banana-3?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-nano-banana-3/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

[**English**](README.md) | **简体中文**

[🎨 视觉案例画廊](#-精选视觉案例画廊) • [🗂️ 54 个案例总目录](#️-案例总目录9-大分类--共-54-个精选案例) • [💻 API 实战代码](#-api-快速上手示例) • [🛠️ 开源生态](#️-开源工具与生态资源) • [🤝 投稿案例](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)

</div>

---

## ✨ 为什么关注 Nano Banana 3？

**Nano Banana 3**（`gemini-nano-banana-3`）是 Google 基于 Gemini 3 多模态推理能力推出的新一代图像生成与编辑模型。相比传统只输出“死图”的 AI 绘画模型，它直接打通了**专业设计与工业化生产管线**：

| 核心能力 | Nano Banana 3 (`gemini-nano-banana-3`) | 传统 AI 生图模型 |
| :--- | :---: | :---: |
| **图层分解（一次输出 3–6 层全画布 RGBA）** | ✅ 原生支持 + 自动补全被遮挡背景 | ❌ 仅输出单层平面图 |
| **分层可编辑 SVG（保留 `<text>` 与 `<g>`）** | ✅ 原生支持 (`SVG_LAYERING`) | ❌ 文字被栅格化无法修改 |
| **原生 Alpha 透明通道（真 4 通道 RGBA）** | ✅ 玻璃折射、发丝、阴影边缘丝滑 | ⚠️ 依赖第三方抠图易留白边 |
| **精准局部编辑（涂抹 / 线稿 / 蒙版）** | ✅ 非编辑区像素级保真 | ⚠️ 容易整图偏移重绘 |
| **风格锁定与一致性（`@style` 标签）** | ✅ 锁定角色、字体与 HEX 品牌色 | ⚠️ 抽卡不稳定 |
| **原生超清母版输出** | ✅ 直出 **2K / 4K / 8K** | ⚠️ 需外挂放大器 |

> 💡 **开发者福利**：本仓库全部 **54 个精选案例** 的中英标题、Prompt 与参数均已整理为结构化 JSON 数据集 [`cases/prompts.json`](cases/prompts.json)，可直接接入批量生成或 Agent 工作流！

---

## 🎨 精选视觉案例画廊

> *以下精选预览图均由 Nano Banana 3 实测生成。点击任意标题即可直达完整 Prompt 与参数配置。*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#case-01">
        <img src="assets/cases/01-layer-decomposition.jpg" alt="4层赛博朋克拉面摊图层分解" width="100%" />
      </a>
      <br />
      <strong><a href="#case-01">案例 01 · 4 层全画布图层分解</a></strong>
      <br />
      <sub>RGBA 透明前景拆分 + 背景自动无痕补全</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-07">
        <img src="assets/cases/02-editable-svg-poster.jpg" alt="瑞士风格可编辑SVG海报" width="100%" />
      </a>
      <br />
      <strong><a href="#case-07">案例 07 · 实时可编辑 SVG 矢量海报</a></strong>
      <br />
      <sub>保留 <code>&lt;g&gt;</code> 分组与可双击修改的 <code>&lt;text&gt;</code> 文字节点</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-13">
        <img src="assets/cases/03-alpha-isometric-assets.jpg" alt="原生透明通道3D游戏素材" width="100%" />
      </a>
      <br />
      <strong><a href="#case-13">案例 13 · 原生透明通道 3D 游戏资产</a></strong>
      <br />
      <sub>真 4 通道 RGBA，玻璃折射与发光边缘零杂边</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-19">
        <img src="assets/cases/04-ecommerce-product-studio.jpg" alt="高奢电商产品摄影" width="100%" />
      </a>
      <br />
      <strong><a href="#case-19">案例 19 · 商业级高奢电商棚拍主图</a></strong>
      <br />
      <sub>真实水面焦散、接地阴影与 100% 瓶身文字保真</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-31">
        <img src="assets/cases/05-comic-storyboard-style.jpg" alt="四格赛博朋克漫画分镜" width="100%" />
      </a>
      <br />
      <strong><a href="#case-31">案例 31 · 四格连载漫画分镜（@style）</a></strong>
      <br />
      <sub>跨机位、跨景别角色外貌与画风零漂移</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-37">
        <img src="assets/cases/06-8k-cinematic-architecture.jpg" alt="原生8K挪威峡湾悬崖别墅" width="100%" />
      </a>
      <br />
      <strong><a href="#case-37">案例 37 · 原生 8K 建筑摄影母版</a></strong>
      <br />
      <sub>中画幅光学质感，直出印刷级 8K 分辨率</sub>
    </td>
  </tr>
</table>

---

## 🗂️ 案例总目录（9 大分类 · 共 54 个精选案例）

| 分类 | 数量 | 核心场景 |
| :--- | :---: | :--- |
| 🧩 **[1. 图层分解与 Live2D 拆分](#1-layer-decomposition)** | 6 个案例 | 单次请求即可将完整画面拆分为 3–6 层像素对齐的全画布 RGBA 图层，并自动补全前景物体背后的背景画面。 |
| ✒️ **[2. 分层可编辑 SVG 与实时文字](#2-editable-svg)** | 6 个案例 | 直接通过 API 输出标准矢量文件（`image/svg+xml`），包含清晰的 `<g>` 图层分组与未栅格化的 `<text>` 文本节点，导入 Figma / Illustrator 即可二次修改。 |
| 💎 **[3. 原生 RGBA 透明通道与游戏/UI素材](#3-native-rgba)** | 6 个案例 | 无需先垫纯色背景再抠图，原生生成 4 通道透明 PNG，完美处理半透明玻璃、发光粒子、毛玻璃和细碎边缘。 |
| 🛍️ **[4. 电商视觉与商业产品摄影](#4-ecommerce-photography)** | 6 个案例 | 商业棚拍级电商视觉，兼具真实焦散光影、自然接地阴影与 100% 瓶身文字/商品细节保真。 |
| ✂️ **[5. 精准局部编辑与无痕重绘](#5-local-editing)** | 6 个案例 | 通过蒙版、线稿或文字标注精准修改局部区域，确保非编辑区像素、光影与人物特征零漂移。 |
| 📖 **[6. 角色一致性与漫画分镜（@style）](#6-character-storyboards)** | 6 个案例 | 结合 `@style` 风格标签，在多格连载漫画、分镜脚本与三视图中保持角色外貌、服装与画风零漂移。 |
| 🚀 **[7. 原生 8K 放大与 3D 重打光](#7-8k-relighting)** | 6 个案例 | 直出印刷级 8K 母版画质，并支持提取像素对齐的深度图、法线图与反照率贴图，打通 WebGL 3D 实时重打光。 |
| 🎨 **[8. 品牌视觉、包装设计与 UI/UX 界面](#8-brand-ui-systems)** | 6 个案例 | 完整品牌识别手册、3D 实体包装打样、杂志封面与高还原度移动端/网页端 UI 界面设计。 |
| 🔬 **[9. 科普图解、教育插画与技术架构图](#9-science-diagrams)** | 6 个案例 | 出版级机械剖面图、可编辑矢量技术架构图、生物医学图谱与历史建筑复原图解。 |

---

<a id="1-layer-decomposition"></a>
## 🧩 1. 图层分解与 Live2D 拆分（6 个案例）

单次请求即可将完整画面拆分为 3–6 层像素对齐的全画布 RGBA 图层，并自动补全前景物体背后的背景画面。

<a id="case-01"></a>
<details open>
<summary><strong>案例 01：4 层赛博朋克霓虹拉面摊图层分解</strong> &nbsp; <code>layer-decomposition</code> <code>rgba</code> <code>parallax</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 2K` · `thinking_level: HIGH`
- **运行脚本**：[`examples/layer_decomposition.py`](examples/layer_decomposition.py)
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
<summary><strong>案例 02：Live2D 虚拟主播立绘 5 层自动拆件</strong> &nbsp; <code>live2d</code> <code>vtuber</code> <code>character-rigging</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 3:4` · `image_size: 4K` · `style: @style anime_game_v2`
```text
Generate a front-facing bust-up anime VTuber character in @style anime_game_v2 and decompose into 5 pixel-registered transparent RGBA layers ready for Live2D rigging: Layer 0 back hair, Layer 1 torso and jacket, Layer 2 face base without eyes/mouth, Layer 3 separated left/right eyes with clean sclera and iris, Layer 4 front bangs and accessories. Ensure clean anti-aliased alpha edges and zero background bleed.
```
</details>

<a id="case-03"></a>
<details>
<summary><strong>案例 03：2.5D 网页视差滚动风景分层素材</strong> &nbsp; <code>parallax</code> <code>web-design</code> <code>landscape</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a misty twilight mountain valley illustration and decompose it into 5 full-canvas parallax layers for web scroll animation: Layer 0 starry twilight sky gradient, Layer 1 distant snow-capped mountain range, Layer 2 mid-ground pine forest ridge with mist, Layer 3 wooden suspension bridge and hiker silhouette, Layer 4 foreground silhouetted pine branches framing the edges. Inpaint all occluded mountain and sky regions cleanly.
```
</details>

<a id="case-04"></a>
<details>
<summary><strong>案例 04：儿童绘本立体书景深分层插画</strong> &nbsp; <code>storybook</code> <code>watercolor</code> <code>children-book</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 4:3` · `image_size: 2K` · `style: @style watercolor_storybook`
```text
Illustrate a cozy woodland fox reading by a mushroom lantern in @style watercolor_storybook and output 4 pixel-aligned layers: Layer 0 watercolor forest clearing backdrop, Layer 1 mossy tree trunk and glowing mushroom, Layer 2 the reading fox character with open book, Layer 3 floating fireflies and foreground ferns. Preserve soft watercolor paper texture across every transparent RGBA layer.
```
</details>

<a id="case-05"></a>
<details>
<summary><strong>案例 05：二次元战斗特效与角色前景分离</strong> &nbsp; <code>vfx</code> <code>anime</code> <code>after-effects</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Decompose this dynamic anime sword-slash action scene into 4 layers for After Effects compositing: Layer 0 ruined stone arena background fully inpainted, Layer 1 atmospheric dust and debris behind the fighter, Layer 2 the swordsman character isolated with crisp alpha edges, Layer 3 glowing cyan lightning slash arc and foreground sparks on pure transparent RGBA.
```
</details>

<a id="case-06"></a>
<details>
<summary><strong>案例 06：等距智能家居剖面图逐层拆分</strong> &nbsp; <code>isometric</code> <code>architecture</code> <code>cutaway</code></summary>

- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 1:1` · `image_size: 4K`
```text
Generate an isometric architectural cutaway of a modern two-story smart home and split into 4 pixel-aligned layers: Layer 0 isometric garden ground plot, Layer 1 ground-floor living room and kitchen interior, Layer 2 second-floor studio and bedroom, Layer 3 solar-panel glass roof and floating IoT sensor icons. Each upper layer must sit cleanly over the lower layers with transparent RGBA background.
```
</details>

---

<a id="2-editable-svg"></a>
## ✒️ 2. 分层可编辑 SVG 与实时文字（6 个案例）

直接通过 API 输出标准矢量文件（`image/svg+xml`），包含清晰的 `<g>` 图层分组与未栅格化的 `<text>` 文本节点，导入 Figma / Illustrator 即可二次修改。

<a id="case-07"></a>
<details open>
<summary><strong>案例 07：瑞士国际主义科技大会可编辑 SVG 海报</strong> &nbsp; <code>svg</code> <code>editable-text</code> <code>poster</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K` · `output_mime: image/svg+xml`
- **运行脚本**：[`examples/svg_layering.py`](examples/svg_layering.py)
```text
Generate a self-contained layered SVG design for a modern Swiss-style tech conference poster. Include a structured <g> group for the Bauhaus geometric background in matte charcoal, electric cyan (#00E5FF), and banana-gold (#FFD84D), a distinct vector emblem group, and live un-rasterized <text> nodes for the headline 'FUTURE HORIZONS 2026' and sub-headline 'THE ERA OF LAYERED AI'. Keep all typography editable in Figma and Illustrator.
```
</details>

<a id="case-08"></a>
<details>
<summary><strong>案例 08：精品咖啡品牌横幅 + HEX 品牌色锁定</strong> &nbsp; <code>svg</code> <code>branding</code> <code>typography</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **运行脚本**：[`examples/svg_layering.ts`](examples/svg_layering.ts)
```text
Create a minimalist specialty coffee brand promotional banner as an editable layered SVG. Preserve live <text> elements for 'ARTISAN ROAST' and 'Single Origin Espresso · Kyoto' while maintaining scene-aware soft drop shadows and subtle warm paper grain in a separate <g> background group. Brand palette: #1A1412, #D4A373, #FAF6F0.
```
</details>

<a id="case-09"></a>
<details>
<summary><strong>案例 09：SaaS 融资路演 PPT 首页（可编辑矢量）</strong> &nbsp; <code>pitch-deck</code> <code>slides</code> <code>svg</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a clean executive pitch-deck title slide as a layered SVG. Group 1: deep midnight-blue subtle mesh background (#0B1120). Group 2: sleek abstract ascending data-curve vector graphic in #38BDF8 and #818CF8. Group 3: live editable <text> nodes for title 'HYPERFLOW AI', subtitle 'Autonomous Revenue Operations · Series A', and footer 'CONFIDENTIAL · Q4 2026'.
```
</details>

<a id="case-10"></a>
<details>
<summary><strong>案例 10：曲面精酿啤酒瓶贴（保留光影与实时文字）</strong> &nbsp; <code>packaging</code> <code>curved-text</code> <code>svg</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Design a craft IPA bottle label wrapped naturally around an amber glass bottle, exporting a layered SVG where the brand title 'SOLAR HOPS IPA' and 'ABV 6.8% · SMALL BATCH' remain live editable <text> paths while preserving realistic cylindrical curvature, subtle condensation reflections, and ambient studio shadow layers.
```
</details>

<a id="case-11"></a>
<details>
<summary><strong>案例 11：开源项目发版社交分享卡片（OpenGraph）</strong> &nbsp; <code>opengraph</code> <code>social-card</code> <code>developer-marketing</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Create a GitHub OpenGraph social preview card (1280x640 aspect) as a layered editable SVG for an open-source release. Include a dark terminal-grid <g> background, glowing accent pill badge, vector logo mark, and live <text> nodes for 'v3.0 RELEASE', 'Zero-Config Edge Runtime', and 'github.com/your-org/project'.
```
</details>

<a id="case-12"></a>
<details>
<summary><strong>案例 12：复古爵士黑胶唱片封面（可改文字图层）</strong> &nbsp; <code>album-cover</code> <code>mid-century</code> <code>retro</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Generate a 1960s Blue Note-inspired mid-century modern jazz vinyl album cover as a layered SVG. Separate <g> groups for textured off-white sleeve paper, bold duotone teal-and-ochre geometric saxophone motif, and live <text> nodes for 'MIDNIGHT QUARTET', 'LIVE AT BLUE HARBOR', and musician credits.
```
</details>

---

<a id="3-native-rgba"></a>
## 💎 3. 原生 RGBA 透明通道与游戏/UI素材（6 个案例）

无需先垫纯色背景再抠图，原生生成 4 通道透明 PNG，完美处理半透明玻璃、发光粒子、毛玻璃和细碎边缘。

<a id="case-13"></a>
<details open>
<summary><strong>案例 13：等距 3D 奇幻 RPG 游戏素材包（原生 RGBA）</strong> &nbsp; <code>alpha-transparency</code> <code>rgba</code> <code>game-assets</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `background: transparent`
```text
Generate a stylized 3D isometric fantasy RPG glowing crystal health potion bottle on a native transparent RGBA background. Render physically plausible semi-transparent glass refraction, soft internal bioluminescent glow, and clean alpha edges without any halo or solid backdrop artifacts. Ready for direct Unity / Godot import.
```
</details>

<a id="case-14"></a>
<details>
<summary><strong>案例 14：毛玻璃拟态 3D 应用图标资产</strong> &nbsp; <code>ui-icons</code> <code>glassmorphism</code> <code>transparent-png</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `style: @style glassmorphism_ui`
```text
Create a frosted glassmorphic 3D cloud-sync app icon in @style glassmorphism_ui with native RGBA alpha transparency. Preserve smooth translucent frost opacity, subtle specular rim highlights, and zero background fill for immediate drop-in use on dark and light web interfaces.
```
</details>

<a id="case-15"></a>
<details>
<summary><strong>案例 15：全息镭射模切可爱贴纸素材（白边透明底）</strong> &nbsp; <code>stickers</code> <code>print-on-demand</code> <code>kawaii</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Generate a cute Shiba Inu astronaut holding a glowing banana star as a die-cut vinyl sticker with a crisp uniform white border and subtle holographic foil sheen on a 100% transparent RGBA background. Zero drop-shadow bleed outside the sticker edge, ready for print-on-demand cutting.
```
</details>

<a id="case-16"></a>
<details>
<summary><strong>案例 16：半透明魔法烟雾与水晶粒子特效贴图</strong> &nbsp; <code>vfx-sprite</code> <code>smoke</code> <code>alpha-gradient</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K`
```text
Render a swirling violet-and-cyan arcane energy vortex with delicate translucent smoke wisps and floating glowing runes on a pure native RGBA transparent background. Ensure smooth alpha-gradient falloff from opaque core to 0% opacity outer wisps for game engine additive/alpha blending.
```
</details>

<a id="case-17"></a>
<details>
<summary><strong>案例 17：SaaS 产品空状态插画（透明底直插网页）</strong> &nbsp; <code>saas-ui</code> <code>empty-state</code> <code>spot-illustration</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 4:3` · `image_size: 2K` · `style: @style editorial_line_art`
```text
Create a clean Notion/Linear-style editorial spot illustration of a tiny paper airplane flying out of an open folder in @style editorial_line_art, using #0F172A ink lines and #38BDF8 accent fill on a completely transparent RGBA background for seamless light/dark mode web embedding.
```
</details>

<a id="case-18"></a>
<details>
<summary><strong>案例 18：2D 横版游戏模块化浮空岛屿贴图</strong> &nbsp; <code>2d-game</code> <code>platformer</code> <code>tileset</code></summary>

- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a hand-painted Studio Ghibli-inspired floating grassy cliff island with hanging vines, mossy rocks, and a tiny wooden signpost on a native transparent RGBA background. Crisp silhouette edges suitable for direct import into Godot, Unity, or Unreal Paper2D.
```
</details>

---

<a id="4-ecommerce-photography"></a>
## 🛍️ 4. 电商视觉与商业产品摄影（6 个案例）

商业棚拍级电商视觉，兼具真实焦散光影、自然接地阴影与 100% 瓶身文字/商品细节保真。

<a id="case-19"></a>
<details open>
<summary><strong>案例 19：高奢植物精华液电商主图（焦散光影）</strong> &nbsp; <code>ecommerce</code> <code>product-photography</code> <code>brand-consistency</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style luxury_editorial`
```text
Transform this reference skincare bottle into an ultra-photorealistic luxury e-commerce hero shot in @style luxury_editorial. Place the frosted-glass botanical serum bottle with brushed gold dropper on a wet travertine stone plinth, surrounded by soft caustic water ripples, warm golden-hour rim lighting, crisp contact shadows, and a delicate eucalyptus leaf shadow. Preserve exact bottle geometry and label typography.
```
</details>

<a id="case-20"></a>
<details>
<summary><strong>案例 20：手机随手拍秒变棚拍白底商品图</strong> &nbsp; <code>segmentation</code> <code>catalog</code> <code>packshot</code></summary>

- **推荐参数**：`mode: Object Segmentation + Upscale` · `aspect_ratio: 4:5` · `image_size: 4K`
```text
Segment the sneaker from the casual phone photo, remove the cluttered room background cleanly, and place it on a seamless studio cyclorama (#F4F4F6) with natural softbox lighting and grounded contact shadow. Maintain 100% stitch, logo, and colorway fidelity.
```
</details>

<a id="case-21"></a>
<details>
<summary><strong>案例 21：旗舰智能手表高速水花飞溅微距广告</strong> &nbsp; <code>watch</code> <code>splash-photography</code> <code>macro</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Stage this titanium smartwatch floating mid-air surrounded by a frozen high-speed crystal-clear water splash against a moody matte-black studio backdrop. Crisp rim lighting accentuating the brushed titanium bezel, sapphire glass reflections, and glowing OLED watch face with zero text distortion.
```
</details>

<a id="case-22"></a>
<details>
<summary><strong>案例 22：沙龙香水极简光影与百叶窗投影大片</strong> &nbsp; <code>perfume</code> <code>shadow-play</code> <code>refraction</code></summary>

- **推荐参数**：`aspect_ratio: 4:5` · `image_size: 4K` · `style: @style minimalist_studio`
```text
Place the uploaded glass perfume bottle on warm sandstone in @style minimalist_studio. Cast crisp diagonal Mediterranean afternoon sunlight through venetian blinds, creating rich amber liquid refraction caustics across the stone surface while keeping the embossed glass typography razor sharp.
```
</details>

<a id="case-23"></a>
<details>
<summary><strong>案例 23：北欧设计师单人椅实景样板间置入</strong> &nbsp; <code>furniture</code> <code>interior-staging</code> <code>ecommerce</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Place this bouclé fabric lounge chair into a sunlit Copenhagen loft apartment with pale oak herringbone flooring, limewash plaster walls, a ceramic floor vase, and soft diffused north-window daylight. Match exact fabric weave texture, oak leg proportions, and floor contact shadows.
```
</details>

<a id="case-24"></a>
<details>
<summary><strong>案例 24：手冲精品咖啡品牌生活方式俯拍图</strong> &nbsp; <code>food-photography</code> <code>flatlay</code> <code>coffee</code></summary>

- **推荐参数**：`aspect_ratio: 1:1` · `image_size: 4K`
```text
Create an editorial overhead flatlay featuring the uploaded kraft coffee bean bag beside a matte-black gooseneck kettle, ceramic dripper with blooming coffee grounds, whole roasted beans, and linen napkin on dark slate. Warm morning side-light, natural film grain, exact bag label preservation.
```
</details>

---

<a id="5-local-editing"></a>
## ✂️ 5. 精准局部编辑与无痕重绘（6 个案例）

通过蒙版、线稿或文字标注精准修改局部区域，确保非编辑区像素、光影与人物特征零漂移。

<a id="case-25"></a>
<details open>
<summary><strong>案例 25：局部蒙版厨房橱柜软装改造</strong> &nbsp; <code>local-editing</code> <code>inpainting</code> <code>architecture</code></summary>

- **推荐参数**：`mode: Local Editing / Mask` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Using the red-masked region only, replace the outdated dark oak kitchen cabinets with matte sage green (#8A9A86) flat-panel cabinetry and brushed brass pulls. Keep the marble countertop, natural window daylight, floor reflections, and every unmasked pixel completely untouched.
```
</details>

<a id="case-26"></a>
<details>
<summary><strong>案例 26：零漂移虚拟试穿与羊毛大衣替换</strong> &nbsp; <code>virtual-try-on</code> <code>fashion</code> <code>local-editing</code></summary>

- **推荐参数**：`mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Swap only the model's outerwear jacket to the uploaded heavyweight charcoal wool trench coat. Preserve exact facial identity, hair strands, hand pose, background street scene, and natural fabric drape shadows matching the overcast ambient lighting.
```
</details>

<a id="case-27"></a>
<details>
<summary><strong>案例 27：电商单品多配色与材质批量换色</strong> &nbsp; <code>colorway</code> <code>material-swap</code> <code>industrial-design</code></summary>

- **推荐参数**：`mode: Local Editing` · `aspect_ratio: 1:1` · `image_size: 4K`
```text
Recolor only the anodized aluminum shell of the headphones to deep forest emerald (#1B4332) with champagne-gold hinge accents, while preserving the exact leather earcup texture, brushed-metal micro-reflections, background lighting, and studio shadow geometry.
```
</details>

<a id="case-28"></a>
<details>
<summary><strong>案例 28：建筑实景季节与蓝调雪夜光影转换</strong> &nbsp; <code>relighting</code> <code>seasonal-swap</code> <code>architecture</code></summary>

- **推荐参数**：`mode: Local Editing / Relighting` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Keep the exact architectural structure, perspective, and street layout of this café storefront, but transform the midday summer scene into a cozy snowy winter blue-hour evening: add soft snow buildup on awnings, warm 2700K golden light glowing from inside the windows, and wet reflective cobblestones.
```
</details>

<a id="case-29"></a>
<details>
<summary><strong>案例 29：人像眼镜与配饰精准佩戴（保留皮肤纹理）</strong> &nbsp; <code>eyewear</code> <code>portrait-editing</code> <code>virtual-try-on</code></summary>

- **推荐参数**：`mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Add the uploaded translucent tortoiseshell optical glasses onto the subject's face with accurate nose-bridge contact shadows and subtle window reflections on the lenses. Do not alter the subject's eyes, skin pores, hairstyle, expression, or background bokeh.
```
</details>

<a id="case-30"></a>
<details>
<summary><strong>案例 30：房产空房清理与软装虚拟布置</strong> &nbsp; <code>real-estate</code> <code>decluttering</code> <code>virtual-staging</code></summary>

- **推荐参数**：`mode: Local Editing` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Remove all moving boxes, tangled cables, and temporary ladders from the floor of this empty living room, cleanly inpaint the oak floorboards, and stage a minimal linen sofa, walnut coffee table, and textured wool rug respecting the exact room perspective and window shadows.
```
</details>

---

<a id="6-character-storyboards"></a>
## 📖 6. 角色一致性与漫画分镜（@style）（6 个案例）

结合 `@style` 风格标签，在多格连载漫画、分镜脚本与三视图中保持角色外貌、服装与画风零漂移。

<a id="case-31"></a>
<details open>
<summary><strong>案例 31：四格赛博朋克信使漫画分镜（@style）</strong> &nbsp; <code>storyboard</code> <code>character-consistency</code> <code>comic</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style neon_anime_cel`
```text
Generate a 4-panel sequential anime comic storyboard in @style neon_anime_cel maintaining strict character consistency for a young female cyberpunk courier (short silver bob hair, yellow techwear jacket, glowing cyan visor): Panel 1 wide shot leaping across neon rooftops; Panel 2 close-up determined expression in rain; Panel 3 over-the-shoulder view holding a holographic package; Panel 4 dramatic low-angle landing on wet asphalt. Clean white gutters.
```
</details>

<a id="case-32"></a>
<details>
<summary><strong>案例 32：品牌吉祥物 6 联表情与动作设定表</strong> &nbsp; <code>mascot</code> <code>character-sheet</code> <code>brand-identity</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style flat_vector_brand`
```text
Using the reference mascot character in @style flat_vector_brand, generate a 3x2 pose and expression sheet (happy wave, deep thinking, celebrating with confetti, coding on laptop, surprised, sleeping) on a pure transparent RGBA background. Keep line weight, proportions, and HEX brand colors (#FFD84D, #1E293B) identical across all 6 poses.
```
</details>

<a id="case-33"></a>
<details>
<summary><strong>案例 33：RPG 游戏主角三视图（正/侧/背）设定稿</strong> &nbsp; <code>turnaround</code> <code>concept-art</code> <code>3d-reference</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style fantasy_concept_art`
```text
Create a clean orthographic character turnaround sheet (front view, side profile, back view) in @style fantasy_concept_art for an armored elven ranger wearing an emerald cloak, leather pauldrons, and engraved bow quiver. Include a separate flat color-swatch strip at the bottom and neutral light-gray studio backdrop for 3D modeling reference.
```
</details>

<a id="case-34"></a>
<details>
<summary><strong>案例 34：电影导演黑色悬疑片 6 格分镜情绪板</strong> &nbsp; <code>film-storyboard</code> <code>cinematography</code> <code>noir</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style neo_noir_cinema`
```text
Generate a 3x2 widescreen cinematic storyboard in @style neo_noir_cinema following the same trench-coated detective through a rainy 1940s train station: (1) establishing wide shot of steam locomotive, (2) low-angle footsteps in puddle, (3) medium shot lighting a match under fedora, (4) extreme close-up of pocket watch, (5) over-the-shoulder silhouette approaching, (6) dramatic high-angle standoff under streetlamp.
```
</details>

<a id="case-35"></a>
<details>
<summary><strong>案例 35：条漫（Webtoon）竖版动作连贯分镜</strong> &nbsp; <code>webtoon</code> <code>manga</code> <code>vertical-comic</code></summary>

- **推荐参数**：`aspect_ratio: 9:16` · `image_size: 4K` · `style: @style webtoon_flat_color`
```text
Create a 3-beat vertical webtoon scroll strip in @style webtoon_flat_color featuring the reference martial-arts protagonist dodging a flying spear: top panel tense eye close-up with speed lines, middle panel mid-air acrobatic backflip, bottom panel dramatic dust-cloud landing. Leave clean white space for dialogue bubbles.
```
</details>

<a id="case-36"></a>
<details>
<summary><strong>案例 36：儿童绘本 4 场景连续故事插画</strong> &nbsp; <code>picture-book</code> <code>gouache</code> <code>storytelling</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `style: @style gouache_storybook`
```text
Illustrate 4 sequential scenes in @style gouache_storybook starring the same little girl in a red raincoat and her tiny yellow duckling: (1) jumping into a garden puddle, (2) sailing a paper boat down a stream, (3) sheltering under a giant sunflower, (4) smiling at a double rainbow. Keep face, raincoat buttons, and duckling size 100% consistent.
```
</details>

---

<a id="7-8k-relighting"></a>
## 🚀 7. 原生 8K 放大与 3D 重打光（6 个案例）

直出印刷级 8K 母版画质，并支持提取像素对齐的深度图、法线图与反照率贴图，打通 WebGL 3D 实时重打光。

<a id="case-37"></a>
<details open>
<summary><strong>案例 37：原生 8K 挪威峡湾悬崖别墅建筑摄影</strong> &nbsp; <code>8k</code> <code>upscaling</code> <code>architecture</code></summary>

- **推荐参数**：`mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
- **运行脚本**：[`examples/upscale_8k.py`](examples/upscale_8k.py)
```text
Create a native 8K architectural photography master of a cantilevered brutalist concrete-and-glass cliffside villa overlooking a misty Norwegian fjord at blue hour. Warm 2700K interior lighting glowing through floor-to-ceiling glass, hyper-detailed wet basalt cliff textures, pine needles, and crystal-clear fjord reflections. Shot on Hasselblad medium format, zero oversharpening.
```
</details>

<a id="case-38"></a>
<details>
<summary><strong>案例 38：深度图 + 法线图 + Albedo 提取（3D 重打光）</strong> &nbsp; <code>depth-map</code> <code>normal-map</code> <code>3d-relighting</code></summary>

- **推荐参数**：`mode: Multi-Map Output` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
For the uploaded hero scene, generate pixel-aligned auxiliary maps: (1) 16-bit normalized depth map, (2) tangent-space surface normal map, and (3) clean albedo map with specular lighting neutralized, suitable for real-time WebGL 3D orbit and dynamic relighting (e.g., PlayBanana3 pipeline).
```
</details>

<a id="case-39"></a>
<details>
<summary><strong>案例 39：原生 8K 顶级机械腕表陀飞轮微距摄影</strong> &nbsp; <code>8k</code> <code>macro</code> <code>horology</code></summary>

- **推荐参数**：`mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
```text
Ultra-detailed native 8K macro studio photograph of an openworked Swiss mechanical tourbillon watch movement. Capture microscopic Côtes de Genève striping, blued steel screws, ruby jewels, brushed titanium bridges, and crisp specular highlights with shallow focus-stacked clarity.
```
</details>

<a id="case-40"></a>
<details>
<summary><strong>案例 40：原生 8K 京都古塔红叶黄金时刻航拍大片</strong> &nbsp; <code>8k</code> <code>landscape</code> <code>aerial</code></summary>

- **推荐参数**：`mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
```text
Native 8K aerial landscape photograph of a five-story wooden Kyoto pagoda emerging from crimson autumn maple foliage at golden hour, soft mountain mist rolling across distant ridges, razor-sharp individual roof tiles and maple leaf clusters, natural Kodak Portra tonal roll-off.
```
</details>

<a id="case-41"></a>
<details>
<summary><strong>案例 41：70 年代老照片无损修复与 8K 高清重制</strong> &nbsp; <code>photo-restoration</code> <code>8k</code> <code>archival</code></summary>

- **推荐参数**：`mode: Upscale / Restore` · `aspect_ratio: 4:3` · `image_size: 8K`
```text
Restore this scratched, faded 1970s color print to native 8K archival quality. Remove dust, creases, and chemical color cast while preserving authentic 35mm film grain, natural skin texture, period clothing weave, and 100% original facial identity without plastic AI smoothing.
```
</details>

<a id="case-42"></a>
<details>
<summary><strong>案例 42：博物馆级厚涂油画 8K 笔触细节母版</strong> &nbsp; <code>8k</code> <code>fine-art</code> <code>oil-painting</code></summary>

- **推荐参数**：`mode: Native 8K Master` · `aspect_ratio: 4:5` · `image_size: 8K`
```text
Create a native 8K fine-art reproduction of a dramatic stormy North Sea seascape painted in thick impasto oil on linen canvas. Resolve microscopic bristle ridges, palette-knife paint peaks, subtle craquelure, and raking gallery spotlight highlights across every brushstroke.
```
</details>

---

<a id="8-brand-ui-systems"></a>
## 🎨 8. 品牌视觉、包装设计与 UI/UX 界面（6 个案例）

完整品牌识别手册、3D 实体包装打样、杂志封面与高还原度移动端/网页端 UI 界面设计。

<a id="case-43"></a>
<details open>
<summary><strong>案例 43：初创品牌 VI 视觉规范 Bento 展示板</strong> &nbsp; <code>brand-identity</code> <code>bento-grid</code> <code>vi-system</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Design a cohesive Bento-grid brand identity presentation board for an eco-robotics startup named 'VERDANT'. Include: minimalist geometric leaf-circuit logo mark, HEX color palette swatches (#0D2818, #4ADE80, #F8FAFC), typography hierarchy card, embossed business card mockup, and tote bag preview—all aligned on a crisp grid.
```
</details>

<a id="case-44"></a>
<details>
<summary><strong>案例 44：高定宇治抹茶金属罐 3D 包装打样</strong> &nbsp; <code>packaging</code> <code>3d-mockup</code> <code>foil-stamping</code></summary>

- **推荐参数**：`aspect_ratio: 4:5` · `image_size: 4K`
```text
Render a photorealistic 3D packaging mockup of a cylindrical matte forest-green aluminum ceremonial matcha tin with debossed gold foil typography 'UJI FIRST HARVEST' and a minimalist washi-paper seal strip. Studio softbox lighting on pale travertine stone.
```
</details>

<a id="case-45"></a>
<details>
<summary><strong>案例 45：暗黑模式 AI 金融 App 界面高保真原型</strong> &nbsp; <code>ui-ux</code> <code>mobile-app</code> <code>fintech</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Showcase 3 sleek iPhone screens floating at subtle isometric angles displaying a dark-mode AI wealth management mobile app UI (#090D16 canvas, emerald #10B981 growth sparklines, glassmorphic portfolio cards, crisp Inter typography, clean bottom tab bar). Razor-sharp legible numbers and labels.
```
</details>

<a id="case-46"></a>
<details>
<summary><strong>案例 46：国际建筑美学杂志封面排版（含刊头）</strong> &nbsp; <code>magazine-cover</code> <code>editorial</code> <code>typography</code></summary>

- **推荐参数**：`aspect_ratio: 3:4` · `image_size: 4K`
```text
Design a luxury architecture magazine cover featuring a sunlit minimalist concrete courtyard house in Kyoto. Bold serif masthead 'MONOLITH' partially layered behind the roofline for depth, crisp cover lines 'THE QUIET CONCRETE ISSUE · WINTER 2026', and minimal barcode corner.
```
</details>

<a id="case-47"></a>
<details>
<summary><strong>案例 47：开发者大会周边物料全家福（工牌/卫衣/贴纸）</strong> &nbsp; <code>merch</code> <code>event-branding</code> <code>flatlay</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a clean overhead studio flatlay of a cohesive tech conference merch kit for 'BANANA CONF 2026': woven black lanyard with holographic speaker badge, heavyweight oversized hoodie folded neatly, matte-black insulated tumbler, and die-cut laptop stickers—all sharing unified #FFD84D and #00E5FF brand graphics.
```
</details>

<a id="case-48"></a>
<details>
<summary><strong>案例 48：法式小酒馆菜单排版（配手绘水彩插画）</strong> &nbsp; <code>menu-design</code> <code>editorial</code> <code>svg</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Design an elegant Parisian bistro dinner menu as a layered editable SVG on textured cotton cream paper (#FAF7F2). Pair classic serif live <text> sections ('ENTRÉES', 'PLATS PRINCIPAUX', 'DESSERTS') with delicate hand-drawn ink-and-watercolor illustrations of oysters, baguette, and wine glass.
```
</details>

---

<a id="9-science-diagrams"></a>
## 🔬 9. 科普图解、教育插画与技术架构图（6 个案例）

出版级机械剖面图、可编辑矢量技术架构图、生物医学图谱与历史建筑复原图解。

<a id="case-49"></a>
<details open>
<summary><strong>案例 49：航空涡扇发动机爆炸剖面工程图解</strong> &nbsp; <code>engineering</code> <code>cutaway</code> <code>technical-illustration</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a museum-grade isometric technical cutaway illustration of a modern high-bypass turbofan jet engine on a clean off-white drafting background. Clearly reveal fan blades, low/high-pressure compressors, combustion chamber with subtle thermal gradient, and turbine stages with crisp leader lines and clean legible callout labels.
```
</details>

<a id="case-50"></a>
<details>
<summary><strong>案例 50：可编辑 SVG 多模态大模型架构图</strong> &nbsp; <code>architecture-diagram</code> <code>academic-paper</code> <code>svg</code></summary>

- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
Generate a publication-quality academic diagram of a Multimodal Vision-Language Transformer architecture as a layered editable SVG. Use color-coded rounded <g> blocks (Vision Encoder #38BDF8, Cross-Attention Fusion #A78BFA, Diffusion Layer Decoder #FBBF24), crisp directional arrows, and live editable <text> labels suitable for NeurIPS / CVPR papers.
```
</details>

<a id="case-51"></a>
<details>
<summary><strong>案例 51：复古博物学植物手绘图鉴（龟背竹解剖）</strong> &nbsp; <code>botanical</code> <code>scientific-illustration</code> <code>vintage</code></summary>

- **推荐参数**：`aspect_ratio: 3:4` · `image_size: 4K`
```text
Illustrate a 19th-century scientific botanical field-guide plate of Monstera deliciosa on warm archival parchment. Show the full fenestrated leaf, cross-section of the spadix fruit, aerial root detail, and fine italic Latin binomial annotations in crisp copperplate ink and delicate watercolor wash.
```
</details>

<a id="case-52"></a>
<details>
<summary><strong>案例 52：等距云原生微服务与边缘计算架构图</strong> &nbsp; <code>cloud-architecture</code> <code>isometric</code> <code>devops</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Create a crisp isometric 3D cloud infrastructure diagram on a dark slate canvas (#0F172A) illustrating Global CDN Edge Nodes -> API Gateway -> Kubernetes Cluster -> Vector Database + Object Storage, connected by glowing cyan data pathways with clean legible service labels.
```
</details>

<a id="case-53"></a>
<details>
<summary><strong>案例 53：医学教材级人类心脏解剖剖面图</strong> &nbsp; <code>medical</code> <code>anatomy</code> <code>textbook</code></summary>

- **推荐参数**：`aspect_ratio: 4:5` · `image_size: 4K`
```text
Render a clean, accurate medical-textbook anatomical cutaway illustration of the human heart showing oxygenated (crimson) and deoxygenated (cobalt) blood flow arrows through the four chambers, aorta, and valves on a pure white background with crisp leader lines and legible anatomical labels.
```
</details>

<a id="case-54"></a>
<details>
<summary><strong>案例 54：古罗马公共浴场历史建筑剖面复原图</strong> &nbsp; <code>history</code> <code>archaeology</code> <code>cutaway</code></summary>

- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K`
```text
Illustrate a richly detailed DK Eyewitness-style historical architectural cutaway of an ancient Roman thermae bathhouse, revealing the underground hypocaust heating furnace, vaulted caldarium steam hall, marble mosaic pools, and tiny period-accurate citizens, with warm sunlit clarity and neat numbered legend callouts.
```
</details>


---

## 💻 API 快速上手示例

> ⚠️ **接口避坑提示**：调用 `gemini-nano-banana-3` 需指定 **`v1beta`** 接口版本与全局节点，并在执行 SVG 分层或图层分解时将超时时间调大至 **300 秒以上**。

| 脚本文件 | 语言 / SDK | 功能说明 |
| :--- | :--- | :--- |
| [`examples/svg_layering.py`](examples/svg_layering.py) | Python (`google-genai`) | 生成带可编辑 `<text>` 与 `<g>` 的 SVG 海报及预览图 |
| [`examples/layer_decomposition.py`](examples/layer_decomposition.py) | Python (`google-genai`) | 一键将场景拆分为 4 张像素对齐的 RGBA PNG 图层 |
| [`examples/upscale_8k.py`](examples/upscale_8k.py) | Python (`google-genai`) | 将本地图片直接无损放大至原生 8K 母版 |
| [`examples/svg_layering.ts`](examples/svg_layering.ts) | TypeScript (`@google/genai`) | Node.js / TS 调用 `ImageTask.SVG_LAYERING` 完整示例 |
| [`examples/conference-poster.svg`](examples/conference-poster.svg) | SVG XML | 可直接下载打开体验的分层可编辑 SVG 成品样例 |

---

## 🛠️ 开源工具与生态资源

### 官方入口
- [Google AI Studio](https://aistudio.google.com/) — 官方在线体验与 Prompt 调试平台
- [Gemini API 官方文档](https://ai.google.dev/gemini-api/docs) — `gemini-nano-banana-3`、SVG 分层与高分辨率参数文档
- [Google DeepMind](https://deepmind.google/) — 官方模型研究与能力介绍

### 社区热门开源项目
- [CodingCatDev/nano-banana-3-layers-starter](https://github.com/CodingCatDev/nano-banana-3-layers-starter) — Python / TypeScript / REST 多语言启动模板，涵盖图层拆分、SVG、硬蒙版与 8K 放大
- [xikhar/playbanana3](https://github.com/xikhar/playbanana3) — 交互式浏览器 3D 工具，将 Nano Banana 3 输出的深度图/法线图/图层转为可旋转重打光 3D 场景
- [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) — 带来源署名的 Nano Banana 3 提示词画廊
- [EvoLinkAI/Awesome-Nano-Banana-3-usecases-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library) — 高质量案例与 Agent 技能库（含自动切图与 Live2D 资产流）
- [runblob/nano-banana-3](https://github.com/runblob/nano-banana-3) — 接入文档、API 价格对比与常见问题汇总
- [Anil-matcha/Nano-Banana-3-API](https://github.com/Anil-matcha/Nano-Banana-3-API) — Python 客户端与文生图/改图工作流集成示例

---

## 🤝 欢迎共建投稿

如果你有惊艳的 Nano Banana 3 作品、Prompt 配方或开源工具，非常欢迎提交（所有入选案例均会标注你的署名与主页链接）：
- **零门槛投稿**：直接填写 [**一键投稿 Issue 表单**](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)，无需会 Git！
- **提交 PR**：参考 [`CONTRIBUTING.md`](CONTRIBUTING.md) 提交 Pull Request，登上贡献者榜单！

---

## 📈 Star 趋势

<a href="https://star-history.com/#smallchao/awesome-nano-banana-3&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=smallchao/awesome-nano-banana-3&type=Date" />
 </picture>
</a>

---

<div align="center">

### ⭐ 如果这 54+ 精选案例给了你灵感或节省了时间，欢迎点一颗 **Star** 支持！

由 [**@smallchao**](https://github.com/smallchao) 持续精选维护 · 关注主页获取更多前沿 AI 创意与开源项目。

</div>
