---
name: luxury-talking-head-editor
description: Automated quiet-luxury and viral-pacing talking-head video fine-editing pipeline using Whisper, LLM EDL planning, two-phase kinetic subtitle choreography, uniform-style AI asset generation, 4-set high-CTR viral cover generation via the host agent's native image generation with speaker likeness reference (quiet-luxury editorial, AI tech pop, retro magazine poster, and warm creator desk in 3:4), and Remotion/FFmpeg rendering. Use when the user wants to fine-edit a talking-head video (口播精剪), add quiet-luxury Chinese/bilingual kinetic subtitles (stacked, depth-overlap, horizontal-shift, word-pop cascade, quote-frame reveal, inline keyword pop), matching highlight cards, magazine PiP frames, uniform-style AI B-roll, 4-set viral covers (网感封面), or auto-bind sound effects and subtle ambient BGM.
---
# luxury-talking-head-editor

Transform raw talking-head footage into polished quiet-luxury, high-retention vertical (9:16) or horizontal (16:9) videos—paired with **4 complete cover sets every time**—using a deterministic pipeline: waveform-first gentle silence cleanup, word-level verbatim-aligned transcription, cinematic two-phase kinetic subtitle choreography, uniform-style AI visual assets, Remotion/FFmpeg rendering, and host-native AI viral cover generation.

## When to Use

Use this skill when the user asks to:

- Fine-edit or polish a raw talking-head video (口播精剪) with a quiet-luxury or viral-pacing aesthetic.
- Add dynamic Chinese or bilingual subtitles using the 3 core layouts (`stacked`, `depth_overlap`, `horizontal_shift`) and high-retention kinetic accents (`inline_keyword_pop`, `word_pop_cascade`, `quote_frame_reveal`, `chapter_number_flash`).
- Generate magazine-style PiP frames, sequential highlight cards, metric impact overlays, or uniform-style AI B-roll assets.
- Generate the **4 standard cover sets** (`quiet_luxury_editorial`, `ai_tech_pop`, `retro_magazine_poster`, `warm_creator_desk`) after finishing every video.
- Auto-bind motion sound effects (whoosh, hit, UI click, riser) and subtle ambient BGM to subtitle and card animations.

## Core Design Principles

Read `references/design-tokens.json` before generating any EDL or visual template. Enforce these non-negotiable rules so outputs stay clean and high-end:

- **Video body vs. cover contrast**: Keep the **video body** restrained and quiet-luxury (strict 3-color ceiling: `#FFFFFF`, luminous champagne-amber gold `#F5C952` / `#E8D49B`, dark charcoal; ban cartoon bubbles, neon strokes, and hard speaker silhouette outlines). Always deliver **4 distinct cover sets** after each video so the creator can A/B test quiet-luxury vs. high-CTR viral styles across Douyin, Xiaohongshu, and WeChat Channels.
- **Strict speaker-likeness lock & host-adaptive native AI image generation (zero GrabCut cutouts, zero stranger faces)**: Never use crude OpenCV/PIL portrait cutouts (`grabCut`) AND **never fall back to text-only appearance descriptions** when generating covers (which invents a random stranger's face). Always extract a clean front-facing hero frame of the real speaker from the talking-head video and pass it as an active visual `image_references` input to the **current host tool's native image-generation capability**:
  - **Gemini**: If the user only uploaded a video (no separate photo), first extract the real speaker frame, build/surface Set 1 (`quiet_luxury_editorial`) via `google:show_file` so the real portrait becomes an active conversation `file_reference`, and then pass that exact filename in `image_references` to Nano Banana (`image_gen:generate_image`) for Sets 2–4 with strict face/hair/glasses preservation.
  - **Codex / ChatGPT**: Pass the extracted speaker hero frame as reference image input to ChatGPT Image (e.g., ChatGPT Image 2.6).
  - **WorkBuddy**: Pass the extracted speaker hero frame as reference image input to WorkBuddy's built-in image generation capability.
  - **Other Agent Hosts (Claude Code / Cursor / MCP)**: Pass the extracted speaker hero frame to whichever native or connected MCP image-generation tool is available in the current runtime.
- **Locked subtitle font trio (Bold + Crisp Edge + Drop Shadow)**: Use only these **3 approved subtitle fonts** across all talking-head videos—always styled **Bold (`font-weight: 700` for body, `800` for colored emphasis)** with a **subtle 2px dark edge + deep black drop shadow**:
  1. **思源宋体** (`Source Han Serif SC` / `Noto Serif SC`) — primary editorial body & clean serif default
  2. **万事全兴体** (`WanShiQuanXingTi`) — high-taste quiet-luxury narrative & hook emphasis
  3. **鼎猎宋刻体** (`DingLieSongKeTi`) — crisp carved-serif accent for golden quotes & key takeaways
- **Commanding chest-hero scale & bold colored-keyword hierarchy**: On 9:16 vertical video (`1080x1920`), place talking-head kinetic subtitles in the **lower safe zone (`68%–74%` from top, cleanly below the chin/mouth)** at a commanding **`72px` base size** (keeping faces completely unobstructed even on tight close-up shots). Whenever a keyword or emphasis clause is highlighted in luminous gold (`#F5C952` / `#E8D49B`), scale it dramatically larger (**`1.35x–1.50x`**, i.e., `96px–108px` on a `72px` base) with extra-bold weight (`800`), subtle entry motion blur (first 3–4 frames), and clean baseline alignment.
- **Wide, unmistakable two-phase speech-triggered motion**: Never use timid 30px nudges or pop both clauses as a static block. Clause 1 enters when spoken; at clause 2's exact `appear_sec`, execute wide, snappy (`180ms–240ms`, exponential ease-out) synchronized transitions with subtle entry motion blur.
- **Verbatim alignment & 10-character line limit**: Keep subtitles faithful to the speaker's actual spoken wording, break Chinese lines by semantic rhythm into 10 characters or fewer, and strip trailing punctuation.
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
3. Choreograph every sentence using the **3 Core Layouts** (strictly driven by exact `appear_sec` keyframes with snappy exponential ease-out and 3-frame entry motion blur) rendered in one of the **3 approved bold + shadowed fonts** (`思源宋体`, `万事全兴体`, `鼎猎宋刻体`):

- **`stacked` (上下错位式)**: Clause 1 enters at center (`dx: 0, dy: 0`, `72px`). When clause 2 is spoken at `appear_sec`, clause 1 glides decisively up-left (`dx: -135px, dy: -52px`) while clause 2 eases in below-right (`dx: +105px, dy: +52px`; if `emphasis: true` in luminous gold `#F5C952`, enlarge to `1.30x` / `94px`).
- **`depth_overlap` (前后景深叠压式)**: Clause 1 enters at 100% opacity and `1.0x` (`72px`). At clause 2's exact `appear_sec`, fire **synchronized dual keyframes**:
  1. Clause 1 recedes into a ghosted editorial backdrop (`opacity: 1.0 -> 0.26`, `scale: 1.0 -> 0.86`, drop heavy stroke so it recedes softly, `dy: -24px`).
  2. Clause 2 punches directly **on top** of clause 1 (`scale: 1.18 -> 1.45` with entry blur-to-sharp snap, `opacity: 0 -> 1.0`, luminous gold `#F5C952`, `~104px`, `dy: +18px`).
- **`horizontal_shift` (左右同步位移式)**: Clause 1 enters centered (`72px`). When clause 2 expands on the lower-right at `appear_sec`, **lock identical start/end keyframes** on both clauses: clause 1 glides strongly left (`dx: 0 -> -165px`) simultaneously as clause 2 slides strongly right (`dx: -40px -> +140px`; if `emphasis: true` in gold, enlarge to `1.30x` / `94px`).

4. Layer **4 High-Retention Kinetic Accents** at hooks, lists, and emphasis beats (strictly rendered in quiet-luxury `#FFFFFF` + `#F5C952` bold + shadowed typography — zero cartoon stickers):

- **`inline_keyword_pop` (句内关键词局部标金大号弹出)**: Split a line into `runs` so the 2–4 core keywords pop in luminous gold `#F5C952` at **`1.35x–1.45x` scale (default `1.38x`, ~100px on 72px base)** with extra-bold weight (`800`), `10px` side breathing margin, snappy scale-punch entry (`1.18x -> 1.0x` on keyword beat), and bottom-baseline alignment.
- **`word_pop_cascade` (逐词卡点阶梯弹射)**: For rapid 3-to-4-beat enumerations, pop each short 2–4 char phrase on its exact word beat with wide diagonal stagger (`±95px`) and a `1.30x -> 1.0x` punch-in (colored emphasis words at `98px` vs. `72px` white base); dim earlier beats down to `32%–38%` opacity as the final emphasis beat lands so the foreground word pops unmistakably.
- **`quote_frame_reveal` (方框引号金句撑开)**: Animate thin minimalist white/gold open-corner quote brackets expanding horizontally around a commanding `94px` luminous gold hook phrase while the `56px` white subline slides underneath.
- **`chapter_number_flash` & `kinetic_direction_cue` (全屏巨型数字闪现与词义驱动动效)**: Flash a **full-height translucent (`26%–34%` opacity, `860px`)** serif numeral (`1 / 2 / 3`) for 0.35s–0.45s before major section titles, and match motion direction to meaning (`impact_drop`, `push_pull`, `split_slide`).

5. Insert a visual pattern-interrupt every 5 to 8 seconds of static talking-head footage:

- `dotted_backdrop`: Darken and blur the background with a subtle champagne dot-grid overlay whenever switching to info cards or PiP.
- `magazine_pip_frame`: Use ONLY during structured info-card/list sections (never in the opening hook). Crop the speaker tightly around head and shoulders inside a rounded frame with a thin champagne-gold border, placing the small caption cleanly *below* the frame.
- `sequential_highlight_cards`: Stack 2 to 4 muted dark-slate cards and light them up sequentially into a champagne-gold gradient with high-contrast dark text and a bright border.
- `metric_impact`: Highlight key takeaways with translucent frosted champagne-gold editorial badges using a 0.24s scale-down punch-in (`1.30x -> 1.0x`).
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

### Step 5: Mandatory 4-Set Viral Cover Generation (Strict Speaker-Likeness Lock, 3:4 Primary)

After rendering every video, **always generate all 4 cover sets** in `3:4` (`aspect_ratio: "3:4"`) strictly locked to the **real speaker's face from the talking-head video** (NEVER generate a stranger from text description alone!):

- **Two-step likeness lock when only a video is uploaded**:
  1. Extract a sharp front-facing hero portrait frame from the video and build **Set 1 (`quiet_luxury_editorial`)** directly from that real frame (or surface the real portrait reference via `google:show_file` so it becomes an active `file_reference` in the conversation).
  2. Pass that active real-portrait `file_reference` into `image_references` when calling the host's native image generator (Gemini Nano Banana / Codex ChatGPT Image 2.6 / WorkBuddy native image gen) for **Sets 2, 3, and 4**, explicitly instructing strict preservation of the speaker's exact face, hair, glasses, and facial features with zero GrabCut cutouts:

1. **Set 1 — `quiet_luxury_editorial` (轻奢暗金杂志风)**: Clean natural real-frame portrait with soft radial studio vignette & dark lower scrim (no hard speaker outline), champagne-gold vertical magazine anchor + dark-frosted pill badge at top, and white + metallic champagne-gold bold Song-serif headline cleanly below the chin.
2. **Set 2 — `ai_tech_pop` (AI 科技爆款风 · 秋芝流)**: Native AI-generated deep navy cyber studio scene featuring the **exact speaker from the reference image** pointing excitedly toward a glowing holographic laptop, giant tilted white & bright yellow `#FFE033` thick-black-outlined hook text (`Text-Behind-Subject`), and a bright red curved pointer arrow.
3. **Set 3 — `retro_magazine_poster` (复古杂志海报风)**: Native AI-generated warm vintage cream textured paper poster (`#EFE8D8`) featuring the **exact speaker from the reference image** gesturing naturally beside a classic retro beige CRT desktop computer (`AI` on screen) on an olive-green felt desk mat, massive tilted deep crimson `#B82925` headline tucked behind his head (`Text-Behind-Subject`), and deep navy bottom process text.
4. **Set 4 — `warm_creator_desk` (暖调书桌干货风 · 阿甜流)**: Native AI-generated sunlit wooden creator studio desk featuring the **exact speaker from the reference image** smiling and gesturing warmly, giant tilted yellow & white thick-black-outlined hook text at top, and 3 crisp playful callout tags along the left edge summarizing the concrete outputs.

### Step 6: Frame QA and Export

Inspect all generated covers and representative video frames visually before delivery:

- Confirm the opening 2–3 seconds show full-screen speaker eye contact (no corner PiP).
- Confirm subtitles sit in the commanding lower safe zone (`68%–74%`) on talking-head shots, use one of the 3 locked fonts (`思源宋体`, `万事全兴体`, `鼎猎宋刻体`) in bold with crisp shadow, execute wide two-phase motion on `appear_sec`, give colored keywords unmistakable `1.35x–1.50x` scale, and stay clear of faces and social UI margins.
- Confirm all 4 covers preserve **exact real speaker likeness** (reject and regenerate immediately if the face looks like a stranger!), have seamless natural lighting (zero cutout edges), and render every Chinese character crisply without garbled glyphs.

## Gotchas

- **Small, timid subtitles pinned at the bottom**: Never render tiny `54px` subtitles with timid `30px` shifts at the very bottom; use commanding `72px` base / `96–108px` luminous gold keywords in the `68%–74%` lower safe zone with wide `105–165px` two-phase shifts and snappy entry motion blur.
- **Generating a stranger's face on covers**: NEVER omit `image_references` and describe the speaker in text alone. Always extract the real speaker's frame from the video, register/surface Set 1 (or the hero portrait) as an active visual reference first, and pass it into `image_references` for Sets 2–4 so every cover is unmistakably the real speaker.
- **Hardcoding a single image vendor or falling back to GrabCut**: Never hardcode only one platform's image tool or use OpenCV `grabCut` portrait cutouts; always route to the current host's native image generation capability with the speaker's likeness reference.
- **Missing any of the 4 cover sets**: Always generate and present all 4 cover sets (`quiet_luxury_editorial`, `ai_tech_pop`, `retro_magazine_poster`, `warm_creator_desk`) after completing every video.
- **Corner PiP in the opening hook**: Never shrink the speaker into a tiny corner box during seconds 0–3; keep the opening full-screen to maximize immediate retention.
- **Unapproved or thin subtitle fonts**: Never use thin/regular font weights or unapproved generic sans fonts for subtitles; stick to **思源宋体**, **万事全兴体**, or **鼎猎宋刻体** with **Bold (`700`/`800`) + black drop shadow**.
- **Dry hard cuts**: Always pair micro-crossfades with a subtle `-24 dB` ambient BGM bed so cut transitions sound natural on headphones.
