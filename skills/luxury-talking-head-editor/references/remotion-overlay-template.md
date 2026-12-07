# Remotion Luxury Overlay Template (`LuxuryOverlay.tsx`)

Copy this component into a Remotion project's `src/LuxuryOverlay.tsx` and bind it to `edl.json` generated in Step 2. Supports true two-phase `stacked`, `depth_overlap`, and `horizontal_shift` keyframe choreography plus `inline_keyword_pop`, `word_pop_cascade`, `quote_frame_reveal`, and `chapter_number_flash`.

```tsx
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";

const LUXURY_EASE = Easing.bezier(0.22, 1, 0.36, 1);
const BASE_SHADOW = "3px 5px 8px rgba(0, 0, 0, 0.78)";
const GOLD = "#E8D49B";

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
  fontFamily?: string;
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
      {line.runs.map((run, idx) => (
        <span
          key={idx}
          style={{
            display: "inline-block",
            color: run.highlight ? GOLD : defaultColor,
            transform: run.scale && run.scale !== 1 ? `scale(${run.scale})` : undefined,
            margin: run.highlight ? "0 4px" : undefined,
          }}
        >
          {run.text}
        </span>
      ))}
    </>
  );
};

export const LuxurySubtitle: React.FC<LuxurySubtitleProps> = ({
  layout,
  lines,
  chapterNumeral,
  fontFamily = "'Noto Serif SC', 'PingFang SC', serif",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const l1 = lines[0];
  const l2 = lines[1];
  const t1Frame = l1 ? Math.round(l1.appearSec * fps) : 0;
  const t2Frame = l2 ? Math.round(l2.appearSec * fps) : 999999;

  const p1 = interpolate(frame, [t1Frame, t1Frame + Math.round(0.22 * fps)], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: LUXURY_EASE,
  });

  const p2 = l2
    ? interpolate(frame, [t2Frame, t2Frame + Math.round(0.26 * fps)], [0, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
        easing: LUXURY_EASE,
      })
    : 0;

  const baseStyle: React.CSSProperties = {
    fontFamily,
    fontSize: 54,
    fontWeight: 700,
    letterSpacing: "0.05em",
    color: "#FFFFFF",
    textShadow: BASE_SHADOW,
    whiteSpace: "nowrap",
  };

  return (
    <AbsoluteFill
      style={{
        justifyContent: "flex-start",
        alignItems: "center",
        paddingTop: "1260px",
        pointerEvents: "none",
      }}
    >
      {layout === "stacked" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16 }}>
          <div
            style={{
              ...baseStyle,
              opacity: p1,
              transform: `translate(${interpolate(p2, [0, 1], [0, -36])}px, ${interpolate(p2, [0, 1], [0, -22])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                color: l2.emphasis ? GOLD : "#FFFFFF",
                opacity: p2,
                transform: `translate(${interpolate(p2, [0, 1], [0, 36])}px, ${interpolate(p2, [0, 1], [28, 0])}px)`,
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
              opacity: p1 * interpolate(p2, [0, 1], [1, 0.3]),
              transform: `scale(${interpolate(p2, [0, 1], [1, 0.9])}) translateY(${interpolate(p2, [0, 1], [0, -18])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                position: "absolute",
                color: GOLD,
                opacity: p2,
                transform: `scale(${interpolate(p2, [0, 1], [0.85, 1.15])}) translateY(16px)`,
              }}
            >
              <RenderRuns line={l2} defaultColor={GOLD} />
            </div>
          )}
        </div>
      )}

      {layout === "horizontal_shift" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
          <div
            style={{
              ...baseStyle,
              opacity: p1,
              transform: `translateX(${interpolate(p2, [0, 1], [0, -110])}px)`,
            }}
          >
            {l1 && <RenderRuns line={l1} />}
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                color: l2.emphasis ? GOLD : "#FFFFFF",
                opacity: p2,
                transform: `translateX(${interpolate(p2, [0, 1], [-30, 70])}px)`,
              }}
            >
              <RenderRuns line={l2} defaultColor={l2.emphasis ? GOLD : "#FFFFFF"} />
            </div>
          )}
        </div>
      )}

      {layout === "word_pop_cascade" && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          {lines.map((line, idx) => {
            const lf = Math.round(line.appearSec * fps);
            if (frame < lf) return null;
            const lp = interpolate(frame, [lf, lf + Math.round(0.18 * fps)], [0, 1], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
              easing: LUXURY_EASE,
            });
            const dx = (idx - (lines.length - 1) / 2) * 56;
            return (
              <div
                key={idx}
                style={{
                  ...baseStyle,
                  fontSize: line.emphasis ? 66 : 56,
                  color: line.emphasis ? GOLD : "#FFFFFF",
                  opacity: lp,
                  transform: `translateX(${dx}px) scale(${interpolate(lp, [0, 1], [1.25, 1.0])})`,
                }}
              >
                <RenderRuns line={line} defaultColor={line.emphasis ? GOLD : "#FFFFFF"} />
              </div>
            );
          })}
        </div>
      )}

      {layout === "quote_frame_reveal" && l1 && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
          <div
            style={{
              position: "relative",
              padding: "16px 40px",
              borderTop: "3px solid rgba(255,255,255,0.88)",
              borderBottom: "3px solid rgba(255,255,255,0.88)",
              opacity: p1,
              transform: `scaleX(${interpolate(p1, [0, 1], [0.72, 1.0])})`,
            }}
          >
            <div style={{ ...baseStyle, fontSize: 62, color: GOLD }}>
              “{l1.text}”
            </div>
          </div>
          {l2 && frame >= t2Frame && (
            <div
              style={{
                ...baseStyle,
                fontSize: 44,
                opacity: p2,
                transform: `translateY(${interpolate(p2, [0, 1], [18, 0])}px)`,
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
                fontSize: 380,
                fontWeight: 900,
                color: "rgba(255,255,255,0.24)",
                transform: `scale(${interpolate(p1, [0, 1], [1.2, 1.0])})`,
                opacity: interpolate(frame, [t1Frame, t1Frame + Math.round(0.35 * fps)], [0.35, 0], {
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
                fontSize: 72,
                color: GOLD,
                opacity: p1,
                transform: `scale(${interpolate(p1, [0, 1], [0.9, 1.0])})`,
              }}
            >
              {l1.text}
            </div>
          )}
        </div>
      )}

      {layout === "single" && l1 && (
        <div style={{ ...baseStyle, opacity: p1 }}>
          <RenderRuns line={l1} />
        </div>
      )}
    </AbsoluteFill>
  );
};
```
