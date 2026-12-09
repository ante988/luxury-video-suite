---
name: viral-cover-maker
description: Standalone 4-set high-CTR viral cover generator for talking-head creators (Xiaohongshu, Douyin, WeChat Channels, YouTube Shorts). Automatically invokes the current host agent's native image generation capability (Gemini Nano Banana, Codex ChatGPT Image 2.6, WorkBuddy native image gen, or connected MCP) with speaker likeness reference to output 4 distinct 3:4 cover archetypes: quiet-luxury editorial, AI tech pop, retro magazine poster, and warm creator desk.
---
# viral-cover-maker

Generate **4 distinct, high-CTR 3:4 viral covers** from any talking-head video or portrait photo—preserving the creator's exact likeness with seamless relighting, natural gestures, `Text-Behind-Subject` depth, and zero crude portrait cutouts.

## Host-Adaptive Native Image Generation Rule

Always default to the **current host runtime's built-in image generation tool** with the speaker's clear portrait passed as a likeness reference (never fall back to OpenCV `grabCut` portrait pasting):

- **Gemini**: Native Nano Banana image generation (`image_gen:generate_image` with `image_references`).
- **Codex / ChatGPT**: Native ChatGPT Image (e.g., ChatGPT Image 2.6) with reference image input.
- **WorkBuddy**: WorkBuddy built-in image generation with reference image input.
- **Other Agent Hosts (Claude Code / Cursor / MCP)**: Route automatically to the available native or MCP image-generation tool.

## Workflow

1. **Extract Speaker Reference & Core Hook**:
   - If given a video, extract 1 sharp, well-lit front-facing frame of the speaker as the likeness reference.
   - Distill the video's core value into a **4–8 Chinese character hook** (never a long sentence), 1 concrete visual prop (laptop, retro CRT, 3D icon), and 3 concise outcome tags.
2. **Generate All 4 Mandatory Cover Archetypes (`3:4` primary ratio)** using the prompt templates in `references/cover-prompts.md`:
   - **Set 1 — `quiet_luxury_editorial` (轻奢暗金杂志风)**: Clean portrait + soft radial vignette + champagne-gold serif headline & minimal magazine anchor.
   - **Set 2 — `ai_tech_pop` (AI 科技爆款风 · 秋芝流)**: Deep navy cyber studio + glowing holographic laptop + tilted white/yellow thick-outlined hook (`Text-Behind-Subject`) + red curved pointer arrow.
   - **Set 3 — `retro_magazine_poster` (复古杂志海报风)**: Warm cream textured paper (`#EFE8D8`) + retro beige CRT desktop (`AI` on screen) + massive tilted crimson headline behind head + deep navy 3-step footer.
   - **Set 4 — `warm_creator_desk` (暖调书桌干货风 · 阿甜流)**: Bright sunlit wooden creator desk + enthusiastic hand gesture + tilted yellow/white outlined hook + 3 playful side outcome pills.
3. **Visual QA**: Inspect every generated cover to confirm exact speaker likeness, natural lighting, zero cutout edges, and crisp, accurate Chinese characters (regenerate immediately if any Chinese glyph is distorted).

## Likeness Lock Rule

- **Strict speaker-likeness lock**: NEVER fall back to text-only appearance descriptions when generating covers. If the user only uploaded a video, first extract a sharp front-facing hero frame, surface/register it as an active visual `file_reference`, and pass it into `image_references` for Sets 2–4 so every cover is unmistakably the real speaker.
