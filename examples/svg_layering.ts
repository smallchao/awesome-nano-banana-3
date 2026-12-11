/**
 * Nano Banana 3 — Layered Editable SVG Example (TypeScript / Node.js)
 *
 * Usage:
 *   npm install @google/genai
 *   export GEMINI_API_KEY="your-paid-tier-api-key"
 *   npx tsx examples/svg_layering.ts
 */

import { GoogleGenAI, ImageTask } from "@google/genai";
import * as fs from "fs";
import * as path from "path";

const ai = new GoogleGenAI({
  httpOptions: {
    apiVersion: "v1beta",
    timeout: 300_000, // 5-minute timeout for layered SVG generation
  },
});

async function runSvgLayeringWorkflow() {
  const outDir = path.join("outputs", "svg_ts");
  fs.mkdirSync(outDir, { recursive: true });

  console.log("[Nano Banana 3] Sending SVG_LAYERING request...");

  const response = await ai.models.generateContent({
    model: "gemini-nano-banana-3",
    contents: [
      {
        text:
          "Design a minimalist promotional banner for a specialty coffee brand. " +
          "Display live editable text: 'ARTISAN ROAST' and subtext 'Single Origin Espresso · Kyoto'. " +
          "Use structured <g> vector layers with warm earth tones and a clean stylized cup emblem.",
      },
    ],
    config: {
      responseModalities: ["TEXT", "IMAGE"],
      imageConfig: {
        task: ImageTask.SVG_LAYERING,
        aspect_ratio: "16:9",
        image_size: "2K",
      },
    },
  });

  const parts = response.candidates?.[0]?.content?.parts ?? [];
  let previewIdx = 0;

  for (const part of parts) {
    if (!part.inlineData?.data || !part.inlineData.mimeType) continue;

    const buffer = Buffer.from(part.inlineData.data, "base64");
    const mime = part.inlineData.mimeType;

    if (mime.includes("svg+xml")) {
      const svgPath = path.join(outDir, "coffee_banner_editable.svg");
      fs.writeFileSync(svgPath, buffer);
      console.log(`  -> Saved editable SVG: ${svgPath}`);
    } else if (mime.includes("png")) {
      const pngPath = path.join(outDir, `coffee_preview_${previewIdx++}.png`);
      fs.writeFileSync(pngPath, buffer);
      console.log(`  -> Saved preview PNG: ${pngPath}`);
    }
  }
}

runSvgLayeringWorkflow().catch(console.error);
