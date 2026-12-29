---
name: camera-studio
mode: operate
colors:
  bg-rail: { light: "#f5f5f5", dark: "#050505" }
  bg-canvas: { light: "#fcfcfc", dark: "#09090b" }
  bg-sidebar: { light: "#f5f5f5", dark: "#050505" }
  bg-surface: { light: "#f1f1f2", dark: "#121215" }
  bg-recessed: { light: "#f2f2f4", dark: "#0e0e11" }
  bg-control: { light: "rgba(9,9,11,0.06)", dark: "#1b1b1f" }
  border-hairline: { light: "rgba(9,9,11,0.08)", dark: "rgba(255,255,255,0.08)" }
  border-strong: { light: "rgba(9,9,11,0.15)", dark: "rgba(255,255,255,0.15)" }
  text-primary: { light: "#09090b", dark: "#fafafa" }
  text-secondary: { light: "#52525b", dark: "#a1a1aa" }
  text-dim: { light: "#63636e", dark: "#82828c" }
  action-primary: { light: "#09090b", dark: "#fafafa" }
  action-primary-ink: { light: "#fafafa", dark: "#09090b" }
  ok: { light: "#166534", dark: "#22c55e" }
  warn: { light: "#92400e", dark: "#f59e0b" }
  danger: { light: "#b91c1c", dark: "#f87171" }
  stage: { light: "#09090b", dark: "#09090b" }
typography:
  body: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif"
  mono: "'Geist Mono', ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, monospace"
  weights: [400, 500, 600]
  scale: "title 20/600, section 13/500, body 14/400, row 14/500, meta 12/400"
spacing: [4, 8, 10, 12, 14, 16, 20, 24, 32]
radii:
  control: "8px"
  surface: "12px"
  modal: "14px"
  chip: "6px"
icons: "inline Lucide-style SVG · 1.6px stroke · 14/16px · currentColor"
---

# Design System: camera-studio

## North Star
A quiet recording desk: neutral chrome so the live picture, the loop ring and the waveform layers carry all the color, with red only while something is actually recording.

## Chrome vs Moments
- **Chrome (95 %)**: Harness Design System v2.1 ("Monochrome Precision", Grok Bot style) — light rail `#f5f5f5`, canvas `#fcfcfc`, surface `#f1f1f2`; dark rail `#050505`, canvas `#09090b`, surface `#121215`, borders 8-15 % opacity, zero dark-mode shadows, zero decorative blue, primary action solid neutral (`#fafafa` / `#09090b` dark, `#09090b` / `#fafafa` light), status in quiet tinted pills.
- **Moment signature**: the stage (camera preview or loop ring on `#09090b`) and the colored layer dots and waveforms; red record state only while filming or recording a loop.

## Token Intent (when to use / never)
- `action-primary`: one solid neutral action per view (Record, Record a loop, Save, Done). Secondary and ghost actions stay quiet.
- `mono`: `Geist Mono` (`tabular-nums`) for live level dB, recording timer, tempo/beat/bar values.
- `ok` / `warn` / `danger`: real state only (connected, warning, clipping, recording, destructive action), as dot, text or quiet tinted chip.
- `stage` and layer colors `l1`-`l8`: canvas drawing only; never on labels or chrome.

## Controls & Components
- Buttons: 36 px desktop (44 px touch), radius 8, weight 500. Pickers: one theme-matched popover (`.pick` + `.pick-menu`) replacing every native select; keyboard Enter/Space/Arrows/Escape, aria combobox/listbox.
- Segmented controls: neutral recessed track, selected segment gets the raised neutral surface; no blue fill. Toggles stay neutral selected.
- Surfaces: `--card` (`#121215` / `#f1f1f2`) for camera/audio control panels, popovers, and dialogs; hairline border, no card-in-card.
- Copy: sentence case, shortest label that keeps the meaning, metadata separated by commas, no middle-dot chains or em-dashes.

## References Measured (2026-12-29)
- `saddlery/template/ui/tokens.css`: Harness Design System v2.1 ("Monochrome Precision", Grok Bot style) canonical tokens and Geist / Geist Mono fonts.
- `emoubarak/agentdesk` `DESIGN.md`: neutral ramps, picker markup and keyboard model, 44 px touch sizes.

## Non-negotiable Don'ts
- Zero raw color or font outside the token blocks (`:root`, `[data-theme]`, dark media block); zero decorative blue.
- Zero Unicode glyph or emoji as a UI icon; zero native `<select>` or visible file input.
- Zero uppercase + tracked eyebrows, zero weight 800/900, zero em-dash or "A · B · C" chains in UI copy.
- Zero card-in-card, zero colored left stripe, zero shadow on dark cards.
- Text stays readable: muted and dim at least 4.5:1 on canvas and surface in both themes; nothing below 12 px.
