# Remotion Luxury Overlay Template (`LuxuryOverlay.tsx`)

Copy this component into a Remotion project's `src/LuxuryOverlay.tsx` and bind it to `edl.json` generated in Step 2. Uses the 3 locked subtitle fonts (**思源宋体 / Source Han Serif SC**, **万事全兴体 / WanShiQuanXingTi**, **鼎猎宋刻体 / DingLieSongKeTi**) in **Bold** with **crisp edge + deep drop shadow**, lower safe-zone placement (`71.5%`, below chin), commanding `72px` base / `96–104px` luminous gold keywords (`#F5C952`), wide two-phase `stacked`, `depth_overlap`, and `horizontal_shift` displacements, entry motion blur, and full-height translucent chapter numerals.

```tsx
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";

const LUXURY_EASE = Easing.bezier(0.16, 1, 0.3, 1);
const BASE_SHADOW = "4px 6px 10px rgba(0, 0, 0, 0.84), 0 0 2px rgba(0, 0, 0, 0.9)";
const GOLD = "#F5C952";

export const APPROVED_SUBTITLE_FONTS = {
  sourceHanSerif: "'Source Han Serif SC', 'Noto Serif SC', '思源宋体', serif",
  wanShiQuanXing: "'万事全兴体', 'WanShiQuanXingTi', 'Source Han Serif SC', serif",
  dingLieSongKe: "'鼎猎宋刻体', 'DingLieSongKeTi', 'Source Han Serif SC', serif",
} as const;

export type SubtitleFontKey = keyof typeof APPROVED_SUBTITLE_FONTS;

export interface TextRun {
  text: string;
  highlight?: boolean;
  scale?: number;
}

export interface SubtitleLine {
  text: string;
  appearSec: number;
  emphasis?: boolean;
  runs?: TextRun[];
}

export interface LuxurySubtitleProps {
  layout:
    | "single"
    | "stacked"
    | "depth_overlap"
    | "horizontal_shift"
    | "word_pop_cascade"
    | "quote_frame_reveal"
    | "chapter_number_flash";
  lines: SubtitleLine[];
  chapterNumeral?: string;
  fontPreset?: SubtitleFontKey;
  fontFamily?: string;
  topOffsetPx?: number;
}

const RenderRuns: React.FC<{ line: SubtitleLine; defaultColor?: string }> = ({
  line,
  defaultColor = "#FFFFFF",
}) => {
  if (!line.runs || line.runs.length === 0) {
    return <>{line.text}</>;
  }
  return (
    <>
      {line.runs.map((run, idx) => {
        const activeScale = run.highlight ? (run.scale && run.scale > 1 ? run.scale : 1.38) : (run.scale ?? 1);
        return (
          <span
            key={idx}
            style={{
              display: "inline-block",
              color: run.highlight ? GOLD : defaultColor,
              fontWeight: run.highlight ? 800 : 700,
              textShadow: BASE_SHADOW,
              transform: activeScale !== 1 ? `scale(${activeScale})` : undefined,
              transformOrigin: "center bottom",
              margin: run.highlight ? "0 10px" : undefined,
            }}
          >
            {run.text}
          </span>
        );
      })}
    </>
  );
};

export const LuxurySubtitle: React.FC<LuxurySubtitleProps> = ({
  layout,
  lines,
  chapterNumeral,
  fontPreset = "sourceHanSerif",
  fontFamily,
  topOffsetPx = 1340,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const resolvedFontFamily = fontFamily ?? APPROVED_SUBTITLE_FONTS[fontPreset];
  const l1 = lines[0];
  const l2 = lines[1];
  const t1Frame = l1 ? Math.round(l1.appearSec * fps) : 0;
  const t2Frame = l2 ? Math.round(l2.appearSec * fps) : 999999;

  const p1 = interpolate(frame, [t1Frame, t1Frame + Math.round(0.20 * fps)], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: LUXURY_EASE,
  });

  const p2 = l2
    ? interpolate(frame, [t2Frame, t2Frame + Math.round(0.22 * fps)], [0, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
        easing: LUXURY_EASE,
      })
    : 0;

  const blur1 = interpolate(p1, [0, 0.65, 1], [6, 1, 0], { extrapolateRight: "clamp" });
  const blur2 = interpolate(p2, [0, 0.65, 1], [7, 1, 0], { extrapolateRight: "clamp" });

  const baseStyle: React.CSSProperties = {
    fontFamily: resolvedFontFamily,
    fontSize: 72,
    fontWeight: 700,
    letterSpacing: "0.04em",
    color: "#FFFFFF",
    textShadow: BASE_SHADOW,
    WebkitTextStroke: "1.5px rgba(0, 0, 0, 0.65)",
    whiteSpace: "nowrap",
  };

  return (
    <AbsoluteFill
      style={{
        justifyContent: "flex-start",
        alignItems: "center",
        paddingTop: `${topOffsetPx}px`,
        pointerEvents: "none",
      }}
    >
      {layout === "stacked" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
          <div
            style={{
              ...baseStyle,
              opacity: p1,
              filter: blur1 > 0.2 ? `blur(${blur1}px)` : undefined,
              transform: `translate(${interpolate(p2, [0, 1], [0, -135])}px, ${interpolate(p2, [0, 1], [0, -48])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                fontSize: l2.emphasis ? 94 : 72,
                fontWeight: l2.emphasis ? 800 : 700,
                color: l2.emphasis ? GOLD : "#FFFFFF",
                opacity: p2,
                filter: blur2 > 0.2 ? `blur(${blur2}px)` : undefined,
                transform: `translate(${interpolate(p2, [0, 1], [-10, 105])}px, ${interpolate(p2, [0, 1], [36, 0])}px)`,
              }}
            >
              <RenderRuns line={l2} defaultColor={l2.emphasis ? GOLD : "#FFFFFF"} />
            </div>
          )}
        </div>
      )}

      {layout === "depth_overlap" && (
        <div style={{ position: "relative", display: "flex", justifyContent: "center", alignItems: "center" }}>
          <div
            style={{
              ...baseStyle,
              opacity: p1 * interpolate(p2, [0, 1], [1, 0.26]),
              transform: `scale(${interpolate(p2, [0, 1], [1, 0.86])}) translateY(${interpolate(p2, [0, 1], [0, -24])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                position: "absolute",
                fontWeight: 800,
                color: GOLD,
                opacity: p2,
                filter: blur2 > 0.2 ? `blur(${blur2}px)` : undefined,
                transform: `scale(${interpolate(p2, [0, 1], [1.18, 1.45])}) translateY(18px)`,
              }}
            >
              <RenderRuns line={l2} defaultColor={GOLD} />
            </div>
          )}
        </div>
      )}

      {layout === "horizontal_shift" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          <div
            style={{
              ...baseStyle,
              opacity: p1,
              transform: `translateX(${interpolate(p2, [0, 1], [0, -165])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                fontSize: l2.emphasis ? 94 : 72,
                fontWeight: l2.emphasis ? 800 : 700,
                color: l2.emphasis ? GOLD : "#FFFFFF",
                opacity: p2,
                filter: blur2 > 0.2 ? `blur(${blur2}px)` : undefined,
                transform: `translateX(${interpolate(p2, [0, 1], [-40, 140])}px)`,
              }}
            >
              <RenderRuns line={l2} defaultColor={l2.emphasis ? GOLD : "#FFFFFF"} />
            </div>
          )}
        </div>
      )}

      {layout === "word_pop_cascade" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
          {lines.map((line, idx) => {
            const lf = Math.round(line.appearSec * fps);
            if (frame < lf) return null;
            const lp = interpolate(frame, [lf, lf + Math.round(0.17 * fps)], [0, 1], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
              easing: LUXURY_EASE,
            });
            const dx = (idx - (lines.length - 1) / 2) * 95;
            return (
              <div
                key={idx}
                style={{
                  ...baseStyle,
                  fontSize: line.emphasis ? 98 : 72,
                  fontWeight: line.emphasis ? 800 : 700,
                  color: line.emphasis ? GOLD : "#FFFFFF",
                  opacity: lp,
                  transform: `translateX(${dx}px) scale(${interpolate(lp, [0, 1], [1.3, 1.0])})`,
                }}
              >
                <RenderRuns line={line} defaultColor={line.emphasis ? GOLD : "#FFFFFF"} />
              </div>
            );
          })}
        </div>
      )}

      {layout === "quote_frame_reveal" && l1 && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 22 }}>
          <div
            style={{
              position: "relative",
              padding: "18px 46px",
              borderTop: "4px solid #F5C952",
              borderBottom: "4px solid #F5C952",
              opacity: p1,
              transform: `scaleX(${interpolate(p1, [0, 1], [0.7, 1.0])})`,
            }}
          >
            <div style={{ ...baseStyle, fontSize: 94, fontWeight: 800, color: GOLD }}>
              “{l1.text}”
            </div>
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                fontSize: 56,
                opacity: p2,
                transform: `translateY(${interpolate(p2, [0, 1], [22, 0])}px)`,
              }}
            >
              {l2.text}
            </div>
          )}
        </div>
      )}

      {layout === "chapter_number_flash" && (
        <div style={{ position: "relative", display: "flex", justifyContent: "center", alignItems: "center" }}>
          {chapterNumeral && (
            <div
              style={{
                position: "absolute",
                fontSize: 860,
                fontWeight: 900,
                color: "rgba(255,255,255,0.30)",
                transform: `scale(${interpolate(p1, [0, 1], [1.15, 1.0])})`,
                opacity: interpolate(frame, [t1Frame, t1Frame + Math.round(0.38 * fps)], [0.36, 0], {
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              {chapterNumeral}
            </div>
          )}
          {l1 && (
            <div
              style={{
                ...baseStyle,
                fontSize: 96,
                fontWeight: 800,
                color: GOLD,
                opacity: p1,
                filter: blur1 > 0.2 ? `blur(${blur1}px)` : undefined,
                transform: `scale(${interpolate(p1, [0, 1], [1.18, 1.0])})`,
              }}
            >
              {l1.text}
            </div>
          )}
        </div>
      )}

      {layout === "single" && l1 && (
        <div
          style={{
            ...baseStyle,
            opacity: p1,
            filter: blur1 > 0.2 ? `blur(${blur1}px)` : undefined,
          }}
        >
          <RenderRuns line={l1} />
        </div>
      )}
    </AbsoluteFill>
  );
};
```
