---
name: luxury-talking-head-editor
description: Automated quiet-luxury and viral-pacing talking-head video fine-editing pipeline using Whisper, LLM EDL planning, two-phase kinetic subtitle choreography, uniform-style AI asset generation, 4-set high-CTR viral cover generation via the host agent's native image generation with speaker likeness reference (quiet-luxury editorial, AI tech pop, retro magazine poster, and warm creator desk in 3:4), and Remotion/FFmpeg rendering. Use when the user wants to fine-edit a talking-head video (口播精剪), add quiet-luxury Chinese/bilingual kinetic subtitles (stacked, depth-overlap, horizontal-shift, word-pop cascade, quote-frame reveal, inline keyword pop), matching highlight cards, magazine PiP frames, uniform-style AI B-roll, 4-set viral covers (网感封面), or auto-bind sound effects and subtle ambient BGM.
---
# luxury-talking-head-editor

Transform raw talking-head footage into polished quiet-luxury, high-retention vertical (9:16) or horizontal (16:9) videos—paired with **4 complete cover sets every time**—using a deterministic pipeline: waveform-first gentle silence cleanup, word-level verbatim-aligned transcription, two-phase kinetic subtitle choreography, uniform-style AI visual assets, Remotion/FFmpeg rendering, and host-native AI viral cover generation.

## When to Use

Use this skill when the user asks to:

- Fine-edit or polish a raw talking-head video (口播精剪) with a quiet-luxury or viral-pacing aesthetic.
- Add dynamic Chinese or bilingual subtitles using the 3 core layouts (`stacked`, `depth_overlap`, `horizontal_shift`) and high-retention kinetic accents (`inline_keyword_pop`, `word_pop_cascade`, `quote_frame_reveal`, `chapter_number_flash`).
- Generate magazine-style PiP frames, sequential highlight cards, metric impact overlays, or uniform-style AI B-roll assets.
- Generate the **4 standard cover sets** (`quiet_luxury_editorial`, `ai_tech_pop`, `retro_magazine_poster`, `warm_creator_desk`) after finishing every video.
- Auto-bind motion sound effects (whoosh, hit, UI click, riser) and subtle ambient BGM to subtitle and card animations.

## Core Design Principles

Read `references/design-tokens.json` before generating any EDL or visual template. Enforce these non-negotiable rules so outputs stay clean and high-end:

- **Video body vs. cover contrast**: Keep the **video body** restrained and quiet-luxury (strict 3-color ceiling: `#FFFFFF`, `#E8D49B`, dark charcoal; ban cartoon bubbles, neon strokes, and hard speaker silhouette outlines). Always deliver **4 distinct cover sets** after each video so the creator can A/B test quiet-luxury vs. high-CTR viral styles across Douyin, Xiaohongshu, and WeChat Channels.
- **Host-adaptive native AI image generation (zero GrabCut cutouts)**: Never use crude OpenCV/PIL portrait cutouts (`grabCut`) to paste the speaker onto viral covers. Always default to the **current host tool's native image-generation capability** with the speaker's portrait passed as a likeness reference:
  - **Gemini**: Use native Nano Banana image generation (`image_gen:generate_image` with `image_references`).
  - **Codex / ChatGPT**: Use native ChatGPT Image (e.g., ChatGPT Image 2.6) image generation with reference image input.
  - **WorkBuddy**: Use WorkBuddy's built-in image generation capability with reference image input.
  - **Other Agent Hosts (Claude Code / Cursor / MCP)**: Invoke whichever native or connected MCP image-generation tool is available in the current runtime.
- **Verbatim alignment & 10-character line limit**: Keep subtitles faithful to the speaker's actual spoken wording (avoid stiff literary rewrites that break audio-visual sync), break Chinese lines by semantic rhythm into 10 characters or fewer, and strip trailing punctuation.
- **Two-phase speech-triggered animation**: Never pop both clauses simultaneously as a static block. Clause 1 enters when spoken; clause 2 triggers a synchronized keyframe transition at its exact `appear_sec` timestamp.
- **Safe zone placement**: On 9:16 vertical video (1080x1920), place base subtitles around 65% to 75% from the top to clear the speaker's face, bottom titles, and right-side social buttons.
- **Luxury shadow spec**: Apply black drop shadow at 60% to 90% opacity, 6% to 15% blur, 5px to 6px offset, at -45 to -60 degrees.
- **Opening hook rule**: Keep the speaker **full-screen** during the opening 2–3 seconds for immediate human eye contact; never shrink the speaker into a corner PiP during the opening hook.

## Workflow Steps

### Step 1: Waveform-First Gentle Audio Cleanup

Run `scripts/preprocess_audio.py` on the input video to trim only long awkward pauses and unfinished trailing dead air while preserving natural breathing rhythm.

```bash
python3 scripts/preprocess_audio.py input.mp4 --output-dir ./work --min-silence-ms 650 --crossfade-ms 25
```

- Always apply 15ms to 30ms audio micro-crossfades (or synced fade-in/out) at every cut point to eliminate abrupt audio pops while keeping frame-accurate A/V sync.
- Verify the final 2 seconds of audio energy so unfinished trailing remarks are cut cleanly with a 150ms tail fade-out.

### Step 2: Word-Level Transcription & Kinetic Subtitle Choreography

1. Transcribe `./work/clean_audio.wav` with Whisper (or Faster-Whisper) using **word-level timestamps**, keeping spoken wording faithful to the audio.
2. Generate a structured Edit Decision List (`./work/edl.json`) conforming to `references/edl-schema.json`.
3. Choreograph every sentence using the **3 Core Layouts** (strictly driven by exact `appear_sec` keyframes):

- **`stacked` (上下错位式)**: Clause 1 enters at the base center position (`dx: 0, dy: 0`). When clause 2 is spoken at `appear_sec`, clause 1 shifts slightly up-left (`dx: -36px, dy: -22px`) while clause 2 eases in below-right (`dx: +36px, dy: +24px`).
- **`depth_overlap` (前后景深叠压式)**: Clause 1 enters at 100% opacity and `1.0x` scale. At clause 2's exact `appear_sec`, fire **synchronized dual keyframes**:
  1. Clause 1 recedes into the background (`opacity: 1.0 -> 0.30`, `scale: 1.0 -> 0.90`, `dy: -18px`).
  2. Clause 2 overlaps directly in front (`scale: 0.85 -> 1.15`, `opacity: 0 -> 1.0`, champagne gold `#E8D49B`, `dy: +16px`).
- **`horizontal_shift` (左右同步位移式)**: Clause 1 enters centered. When clause 2 expands on the lower-right at `appear_sec`, **lock identical start/end keyframes** on both clauses: clause 1 shifts left (`dx: 0 -> -110px`) simultaneously as clause 2 slides in to the right (`dx: -30px -> +70px`).

4. Layer **4 High-Retention Kinetic Accents** at hooks, lists, and emphasis beats (strictly rendered in quiet-luxury `#FFFFFF` + `#E8D49B` typography — zero cartoon stickers):

- **`inline_keyword_pop` (句内关键词局部标金放大)**: Split a line into `runs` so the 2–4 core keywords render in champagne gold `#E8D49B` at `1.12x` scale.
- **`word_pop_cascade` (逐词卡点阶梯弹射)**: For rapid 3-to-4-beat enumerations, pop each short 2–4 char phrase on its exact word beat with diagonal stagger and a `1.25x -> 1.0x` punch-in.
- **`quote_frame_reveal` (方框引号金句撑开)**: Animate a thin minimalist white/gold open-corner quote bracket expanding horizontally around the key hook phrase while the secondary line slides underneath.
- **`chapter_number_flash` & `kinetic_direction_cue` (章节巨型数字闪现与词义驱动动效)**: Flash a full-bleed low-opacity (`22%–28%`) serif numeral (`01 / 02 / 03`) for 0.35s–0.45s before major section titles, and match motion direction to meaning (`impact_drop`, `push_pull`, `split_slide`).

5. Insert a visual pattern-interrupt every 5 to 8 seconds of static talking-head footage:

- `dotted_backdrop`: Darken and blur the background with a subtle champagne dot-grid overlay whenever switching to info cards or PiP.
- `magazine_pip_frame`: Use ONLY during structured info-card/list sections (never in the opening hook). Crop the speaker tightly around head and shoulders inside a rounded frame with a thin champagne-gold border, placing the small caption cleanly *below* the frame.
- `sequential_highlight_cards`: Stack 2 to 4 muted dark-slate cards and light them up sequentially into a champagne-gold gradient with high-contrast dark text and a bright border.
- `metric_impact`: Highlight key takeaways with translucent frosted champagne-gold editorial badges using a 0.28s scale-down punch-in (`1.28x -> 1.0x`).
- `jump_cut_zoom`: Apply subtle `1.06x–1.08x` editorial zoom shifts on pure talking-head emphasis segments.

### Step 3: Uniform-Style AI Visual Asset Generation

When the script references concrete nouns, workflows, or deliverables:

1. Extract all visualizable entities into the `ai_assets` array of `edl.json`.
2. Call the **host environment's native image generation tool** (Gemini Nano Banana / Codex ChatGPT Image 2.6 / WorkBuddy native image gen / connected MCP) with one locked art-direction prompt suffix across the entire video (e.g., `9:16 vertical, low-poly geometric 3D render, dark charcoal and matte champagne gold, minimalist luxury aesthetic`).
3. Play B-roll full-screen cleanly (without a cramped corner PiP) unless accompanying structured step cards.

### Step 4: Auto-Bind Sound Effects, Ambient BGM, and Render

1. Map every motion event in `edl.json` automatically using `sfx_map` in `references/design-tokens.json`:

- Slide / horizontal shift / scene switch -> `whoosh` (-14.5 dB)
- Metric impact / depth_overlap punch-in / chapter flash -> `hit` (-11.5 dB)
- Word-pop cascade / subtitle pop / card highlight -> `ui_click` (-16.5 dB) or `water_drop` (-17.5 dB)
- Section buildup -> `riser` (-14.5 dB)

2. Lay an ultra-subtle quiet-luxury ambient pad / Lo-fi BGM track at `-24 dB` to `-22 dB` underneath speech (-14 LUFS target) so silence cuts feel velvety and seamless.
3. Feed `edl.json` and `./work/clean_video.mp4` into Remotion (`references/remotion-overlay-template.md`) or the FFmpeg compositor to render the final MP4.

### Step 5: Mandatory 4-Set Viral Cover Generation (Host-Native AI Synthesis, 3:4 Primary)

After rendering every video, **always generate all 4 cover sets** in `3:4` (`aspect_ratio: "3:4"`) by calling the **host platform's built-in image generation capability** directly—passing a clear hero frame or portrait of the speaker as the likeness reference (Gemini → Nano Banana / `image_gen:generate_image`; Codex → ChatGPT Image 2.6; WorkBuddy → WorkBuddy native image generator; other hosts → available native/MCP image tool)—so the creator is **natively relit, naturally posed, and seamlessly blended with zero cutout artifacts**:

1. **Set 1 — `quiet_luxury_editorial` (轻奢暗金杂志风)**: Clean natural portrait with soft radial studio vignette & dark lower scrim (no hard speaker outline), champagne-gold vertical magazine anchor + pill badge at top, and white + metallic champagne-gold gradient serif headline cleanly below the chin.
2. **Set 2 — `ai_tech_pop` (AI 科技爆款风 · 秋芝流)**: Native AI-generated deep navy cyber studio scene featuring the exact speaker pointing excitedly toward a glowing holographic laptop (`PPT / 文档 / 网页`), giant tilted white & bright yellow `#FFE033` thick-black-outlined hook text (`Text-Behind-Subject`), and a bright red curved pointer arrow.
3. **Set 3 — `retro_magazine_poster` (复古杂志海报风)**: Native AI-generated warm vintage cream textured paper poster (`#EFE8D8`) featuring the exact speaker gesturing naturally beside a classic retro beige CRT desktop computer (`AI` on screen) on an olive-green felt desk mat, massive tilted deep crimson `#B82925` headline tucked behind his head (`Text-Behind-Subject`), and deep navy bottom process text (`打开 → 执行 → 交付`).
4. **Set 4 — `warm_creator_desk` (暖调书桌干货风 · 阿甜流)**: Native AI-generated sunlit wooden creator studio desk featuring the exact speaker smiling and gesturing warmly, giant tilted yellow & white thick-black-outlined hook text at top, and 3 crisp playful callout tags along the left edge summarizing the concrete outputs.

### Step 6: Frame QA and Export

Inspect all generated covers and representative video frames visually before delivery:

- Confirm the opening 2–3 seconds show full-screen speaker eye contact (no corner PiP).
- Confirm subtitles match spoken audio timing and wording, execute true two-phase motion on `appear_sec`, and stay clear of faces and social UI margins.
- Confirm all 4 covers preserve exact speaker likeness, have seamless natural lighting (zero cutout edges), and render every Chinese character crisply without garbled glyphs (if any Chinese glyph in a generated cover is distorted, immediately regenerate that cover with a tightened prompt).

## Gotchas

- **Hardcoding a single image vendor or falling back to GrabCut**: Never hardcode only one platform's image tool or use OpenCV `grabCut` portrait cutouts; always route to the current host's native image generation capability (Gemini Nano Banana, Codex ChatGPT Image 2.6, WorkBuddy native image gen, etc.) with the speaker's likeness reference.
- **Missing any of the 4 cover sets**: Always generate and present all 4 cover sets (`quiet_luxury_editorial`, `ai_tech_pop`, `retro_magazine_poster`, `warm_creator_desk`) after completing every video.
- **Corner PiP in the opening hook**: Never shrink the speaker into a tiny corner box during seconds 0–3; keep the opening full-screen to maximize immediate retention.
- **Static two-line blocks**: Never fade in both lines of `stacked`, `depth_overlap`, or `horizontal_shift` at the same frame; always trigger the second phase on clause 2's spoken `appear_sec` with synchronized keyframes.
- **Dry hard cuts**: Always pair micro-crossfades with a subtle `-24 dB` ambient BGM bed so cut transitions sound natural on headphones.
