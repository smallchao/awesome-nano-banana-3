<div align="center">

<img src="assets/banner.jpg" alt="Awesome Nano Banana 3 Banner" width="100%" />

# 🍌 Awesome Nano Banana 3

**全网精选 Google `gemini-nano-banana-3` 高质量案例、提示词、图层分解、可编辑 SVG、8K 工作流与开源生态合集**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-nano-banana-3?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-nano-banana-3/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-nano-banana-3?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-nano-banana-3/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

[**English**](README.md) | **简体中文**

[🎨 视觉案例画廊](#-精选视觉案例画廊) • [🧩 图层分解 & Live2D](#-1-图层分解与-live2d-拆分) • [✒️ 可编辑 SVG](#-2-分层可编辑-svg-与实时文字) • [💎 原生透明通道](#-3-原生-rgba-透明通道与游戏ui素材) • [💻 API 实战代码](#-api-快速上手示例) • [🛠️ 开源生态](#️-开源工具与生态资源) • [🤝 投稿案例](https://github.com/smallchao/awesome-nano-banana-3/issues/new?template=submit-case.yml)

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

> 💡 **开发者福利**：本仓库所有精选案例的 Prompt 与参数均已整理为结构化 JSON 数据集 [`cases/prompts.json`](cases/prompts.json)，方便直接接入批量生成或 Agent 工作流！

---

## 🎨 精选视觉案例画廊

> *以下精选预览图均由 Nano Banana 3 实测生成。点击任意标题即可直达完整 Prompt 与参数配置。*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#案例-014-层赛博朋克霓虹拉面摊图层分解">
        <img src="assets/cases/01-layer-decomposition.jpg" alt="4层赛博朋克拉面摊图层分解" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-014-层赛博朋克霓虹拉面摊图层分解">01. 4 层全画布图层分解</a></strong>
      <br />
      <sub>RGBA 透明前景拆分 + 背景自动无痕补全</sub>
    </td>
    <td width="50%" align="center">
      <a href="#案例-03瑞士国际主义科技大会可编辑-svg-海报">
        <img src="assets/cases/02-editable-svg-poster.jpg" alt="瑞士风格可编辑SVG海报" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-03瑞士国际主义科技大会可编辑-svg-海报">02. 实时可编辑 SVG 矢量海报</a></strong>
      <br />
      <sub>保留 <code>&lt;g&gt;</code> 分组与可双击修改的 <code>&lt;text&gt;</code> 文字节点</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#案例-05等距-3d-奇幻-rpg-游戏素材包原生-rgba">
        <img src="assets/cases/03-alpha-isometric-assets.jpg" alt="原生透明通道3D游戏素材" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-05等距-3d-奇幻-rpg-游戏素材包原生-rgba">03. 原生透明通道 3D 游戏资产</a></strong>
      <br />
      <sub>真 4 通道 RGBA，玻璃折射与发光边缘零杂边</sub>
    </td>
    <td width="50%" align="center">
      <a href="#案例-07高奢植物精华液电商主图焦散光影">
        <img src="assets/cases/04-ecommerce-product-studio.jpg" alt="高奢电商产品摄影" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-07高奢植物精华液电商主图焦散光影">04. 商业级高奢电商棚拍主图</a></strong>
      <br />
      <sub>真实水面焦散、接地阴影与 100% 瓶身文字保真</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#案例-11四格赛博朋克信使漫画分镜style">
        <img src="assets/cases/05-comic-storyboard-style.jpg" alt="四格赛博朋克漫画分镜" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-11四格赛博朋克信使漫画分镜style">05. 四格连载漫画分镜（@style）</a></strong>
      <br />
      <sub>跨机位、跨景别角色外貌与画风零漂移</sub>
    </td>
    <td width="50%" align="center">
      <a href="#案例-13原生-8k-挪威峡湾悬崖别墅建筑摄影">
        <img src="assets/cases/06-8k-cinematic-architecture.jpg" alt="原生8K挪威峡湾悬崖别墅" width="100%" />
      </a>
      <br />
      <strong><a href="#案例-13原生-8k-挪威峡湾悬崖别墅建筑摄影">06. 原生 8K 建筑摄影母版</a></strong>
      <br />
      <sub>中画幅光学质感，直出印刷级 8K 分辨率</sub>
    </td>
  </tr>
</table>

---

## 🧩 1. 图层分解与 Live2D 拆分

单次请求即可将完整画面拆分为 3–6 层像素对齐的全画布 RGBA 图层，并自动补全前景物体背后的背景画面。

### 案例 01：4 层赛博朋克霓虹拉面摊图层分解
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

### 案例 02：Live2D 虚拟主播（VTuber）立绘自动拆件
- **推荐参数**：`mode: Layer Decomposition` · `aspect_ratio: 3:4` · `image_size: 4K` · `@style anime_game_v2`
```text
Generate a front-facing bust-up anime VTuber character in @style anime_game_v2 and decompose into 5 pixel-registered transparent RGBA layers ready for Live2D rigging: Layer 0 back hair, Layer 1 torso and jacket, Layer 2 face base without eyes/mouth, Layer 3 separated left/right eyes with clean sclera and iris, Layer 4 front bangs and accessories. Ensure clean anti-aliased alpha edges and zero background bleed.
```

---

## ✒️ 2. 分层可编辑 SVG 与实时文字

直接通过 API 输出标准矢量文件（`image/svg+xml`），包含清晰的 `<g>` 图层分组与未栅格化的 `<text>` 文本节点，导入 Figma / Illustrator 即可二次修改文案与排版。

### 案例 03：瑞士国际主义科技大会可编辑 SVG 海报
- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **示例文件与代码**：[`examples/conference-poster.svg`](examples/conference-poster.svg) · [`examples/svg_layering.py`](examples/svg_layering.py)
```text
Generate a self-contained layered SVG design for a modern Swiss-style tech conference poster. Include a structured <g> group for the Bauhaus geometric background in matte charcoal, electric cyan (#00E5FF), and banana-gold (#FFD84D), a distinct vector emblem group, and live un-rasterized <text> nodes for the headline 'FUTURE HORIZONS 2026' and sub-headline 'THE ERA OF LAYERED AI'. Keep all typography editable in Figma and Illustrator.
```

### 案例 04：品牌宣传横幅 + HEX 品牌色锁定
- **推荐参数**：`task: SVG_LAYERING` · `aspect_ratio: 16:9` · `image_size: 2K`
- **运行脚本**：[`examples/svg_layering.ts`](examples/svg_layering.ts)
```text
Create a minimalist specialty coffee brand promotional banner as an editable layered SVG. Preserve live <text> elements for 'ARTISAN ROAST' and 'Single Origin Espresso · Kyoto' while maintaining scene-aware soft drop shadows and subtle warm paper grain in a separate <g> background group. Brand palette: #1A1412, #D4A373, #FAF6F0.
```

---

## 💎 3. 原生 RGBA 透明通道与游戏/UI素材

无需先垫纯色背景再抠图，原生生成 4 通道透明 PNG，完美处理半透明玻璃、发光粒子和柔和阴影。

### 案例 05：等距 3D 奇幻 RPG 游戏素材包（原生 RGBA）
- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `background: transparent`
```text
Generate a stylized 3D isometric fantasy RPG glowing crystal health potion bottle on a native transparent RGBA background. Render physically plausible semi-transparent glass refraction, soft internal bioluminescent glow, and clean alpha edges without any halo or solid backdrop artifacts. Ready for direct Unity / Godot import.
```

### 案例 06：毛玻璃 3D UI 图标资产
- **推荐参数**：`mode: Native Alpha RGBA` · `aspect_ratio: 1:1` · `image_size: 2K` · `@style glassmorphism_ui`
```text
Create a frosted glassmorphic 3D cloud-sync app icon in @style glassmorphism_ui with native RGBA alpha transparency. Preserve smooth translucent frost opacity, subtle specular rim highlights, and zero background fill for immediate drop-in use on dark and light web interfaces.
```

---

## 🛍️ 4. 电商视觉与商业产品摄影

### 案例 07：高奢植物精华液电商主图（焦散光影）
- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `@style luxury_editorial`
```text
Transform this reference skincare bottle into an ultra-photorealistic luxury e-commerce hero shot in @style luxury_editorial. Place the frosted-glass botanical serum bottle with brushed gold dropper on a wet travertine stone plinth, surrounded by soft caustic water ripples, warm golden-hour rim lighting, crisp contact shadows, and a delicate eucalyptus leaf shadow. Preserve exact bottle geometry and label typography.
```

### 案例 08：手机随手拍秒变棚拍白底商品图
- **推荐参数**：`mode: Object Segmentation + Upscale` · `aspect_ratio: 4:5` · `image_size: 4K`
```text
Segment the sneaker from the casual phone photo, remove the cluttered room background cleanly, and place it on a seamless studio cyclorama (#F4F4F6) with natural softbox lighting and grounded contact shadow. Maintain 100% stitch, logo, and colorway fidelity.
```

---

## ✂️ 5. 精准局部编辑与无痕重绘

### 案例 09：局部蒙版室内软装改造
- **推荐参数**：`mode: Local Editing / Mask` · `aspect_ratio: 16:9` · `image_size: 4K`
```text
Using the red-masked region only, replace the outdated dark oak kitchen cabinets with matte sage green (#8A9A86) flat-panel cabinetry and brushed brass pulls. Keep the marble countertop, natural window daylight, floor reflections, and every unmasked pixel completely untouched.
```

### 案例 10：零漂移虚拟试穿与面料替换
- **推荐参数**：`mode: Local Editing` · `aspect_ratio: 3:4` · `image_size: 2K`
```text
Swap only the model's outerwear jacket to the uploaded heavyweight charcoal wool trench coat. Preserve exact facial identity, hair strands, hand pose, background street scene, and natural fabric drape shadows matching the overcast ambient lighting.
```

---

## 📖 6. 角色一致性与漫画分镜（`@style`）

### 案例 11：四格赛博朋克信使漫画分镜（`@style`）
- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `@style neon_anime_cel`
```text
Generate a 4-panel sequential anime comic storyboard in @style neon_anime_cel maintaining strict character consistency for a young female cyberpunk courier (short silver bob hair, yellow techwear jacket, glowing cyan visor): Panel 1 wide shot leaping across neon rooftops; Panel 2 close-up determined expression in rain; Panel 3 over-the-shoulder view holding a holographic package; Panel 4 dramatic low-angle landing on wet asphalt. Clean white gutters.
```

### 案例 12：品牌吉祥物 6 联表情与动作设定表
- **推荐参数**：`aspect_ratio: 16:9` · `image_size: 4K` · `@style flat_vector_brand`
```text
Using the reference mascot character in @style flat_vector_brand, generate a 3x2 pose and expression sheet (happy wave, deep thinking, celebrating with confetti, coding on laptop, surprised, sleeping) on a pure transparent RGBA background. Keep line weight, proportions, and HEX brand colors (#FFD84D, #1E293B) identical across all 6 poses.
```

---

## 🚀 7. 原生 8K 放大与 3D 重打光

### 案例 13：原生 8K 挪威峡湾悬崖别墅建筑摄影
- **推荐参数**：`mode: Native 8K Master` · `aspect_ratio: 16:9` · `image_size: 8K`
- **运行脚本**：[`examples/upscale_8k.py`](examples/upscale_8k.py)
```text
Create a native 8K architectural photography master of a cantilevered brutalist concrete-and-glass cliffside villa overlooking a misty Norwegian fjord at blue hour. Warm 2700K interior lighting glowing through floor-to-ceiling glass, hyper-detailed wet basalt cliff textures, pine needles, and crystal-clear fjord reflections. Shot on Hasselblad medium format, zero oversharpening.
```

### 案例 14：深度图 + 法线图提取（WebGL 3D 实时重打光）
- **推荐参数**：`mode: Multi-Map Output` · `aspect_ratio: 16:9` · `image_size: 2K`
```text
For the uploaded hero scene, generate pixel-aligned auxiliary maps: (1) 16-bit normalized depth map, (2) tangent-space surface normal map, and (3) clean albedo map with specular lighting neutralized, suitable for real-time WebGL 3D orbit and dynamic relighting (e.g., PlayBanana3 pipeline).
```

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

### ⭐ 如果这个合集给了你灵感或节省了时间，欢迎点一颗 **Star** 支持！

由 [**@smallchao**](https://github.com/smallchao) 持续精选维护 · 关注主页获取更多前沿 AI 创意与开源项目。

</div>
