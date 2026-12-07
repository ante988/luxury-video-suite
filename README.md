# Luxury Video Suite — 轻奢网感口播精剪 + 4 套爆款封面 Agent Skills

一套开箱即用的跨平台 Agent Skills 套件（包含**口播视频精剪** + **4 套爆款主图封面生成**），兼容 **Gemini / Codex / Claude Code / Cursor / WorkBuddy** 等主流 Agent 宿主。

![4-Set Viral Cover Showcase](assets/showcase_4_covers.jpg)

## 包含的 2 个核心 Skill / Included Skills

| Skill | 核心能力 | 适用场景 |
|---|---|---|
| `luxury-talking-head-editor` | 波形去气口 + 两段式三式动态字幕（上下/前后/左右）+ 4 种网感字幕动效 + 香槟金要点卡 + 统一画风 AI B-roll + 卡点音效与 `-24 dB` 氛围底噪 + Remotion/FFmpeg 分镜渲染 | 竖屏口播全自动精剪（完整流程，剪完自动衔接出 4 套封面） |
| `viral-cover-maker` | 跨宿主自动调用原生生图能力（带主播人像参考，零抠图痕迹），一键输出 **4 套 3:4 爆款封面**（轻奢暗金杂志风 / AI 科技爆款风 / 复古杂志海报风 / 暖调书桌干货风） | 单独做高点击率小红书/抖音/视频号封面，或配合剪辑出片 |

## 跨宿主原生生图自动路由 / Host-Adaptive Image Generation

套件不锁死任何单一厂商生图接口，默认自动调用当前宿主工具的原生生图能力：
- **Gemini** → Nano Banana 原生生图
- **Codex / ChatGPT** → ChatGPT Image（如 ChatGPT Image 2.6）
- **WorkBuddy** → WorkBuddy 内置生图能力
- **Claude Code / Cursor / 其他宿主** → 自动路由到当前已接入的原生或 MCP 生图工具

## 目录结构 / Repository Layout

```text
luxury-video-suite/
├── README.md
├── LICENSE
├── assets/
│   └── showcase_4_covers.jpg
└── skills/
    ├── luxury-talking-head-editor/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── design-tokens.json
    │   │   ├── edl-schema.json
    │   │   └── remotion-overlay-template.md
    │   └── scripts/
    │       └── preprocess_audio.py
    └── viral-cover-maker/
        ├── SKILL.md
        └── references/
            └── cover-prompts.md
```

## 快速安装 / Installation

### 方式 1：一键 CLI 安装整套 Skills（推荐）

```bash
npx skills add https://github.com/ante988/luxury-video-suite
```

### 方式 2：手动复制到对应工具目录

将 `skills/` 下的两个文件夹复制到对应目录即可：
- **Claude Code**：`~/.claude/skills/`
- **Codex**：`~/.codex/skills/`
- **Cursor**：`.cursor/skills/`
- **Gemini / WorkBuddy**：在 Skills 管理界面导入文件夹

## 使用示例 / Quickstart Prompts

**1. 完整口播精剪 + 4 套封面：**
> 用 `luxury-talking-head-editor` 帮我精剪这段竖屏口播，加上两段式动态字幕、香槟金要点卡、统一低多边形配图和卡点音效，并输出 Remotion 分镜与 4 套 3:4 封面。

**2. 单独制作 4 套爆款主图封面：**
> 用 `viral-cover-maker` 结合我这张人像照片，以「AI 接管浏览器，彻底解放双手」为主题，直接调用当前工具的生图能力出 4 套 3:4 封面。

## License

MIT
