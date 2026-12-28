---
name: camera-studio
mode: operate
colors:
  bg-canvas: { light: "#f5f5f6", dark: "#141414" }
  bg-sidebar: { light: "#efeff1", dark: "#141414" }
  bg-surface: { light: "#ffffff", dark: "#1a1a1a" }
  bg-recessed: { light: "#f1f1f3", dark: "#181818" }
  bg-control: { light: "rgba(20,20,20,0.06)", dark: "rgba(255,255,255,0.07)" }
  border-hairline: { light: "rgba(20,20,20,0.075)", dark: "rgba(255,255,255,0.065)" }
  border-strong: { light: "rgba(20,20,20,0.13)", dark: "rgba(255,255,255,0.11)" }
  text-primary: { light: "#1c1c1e", dark: "#f2f2f2" }
  text-secondary: { light: "#5f5f64", dark: "#a3a3a7" }
  text-faint: { light: "#6c6c71", dark: "#8c8c91" }
  action-primary: { light: "#1a1a1a", dark: "#f0f0f0" }
  action-primary-ink: { light: "#ffffff", dark: "#141414" }
  accent: { light: "#0071e3", dark: "#2f8fff" }
  ok: { light: "#186f3b", dark: "#4cc38a" }
  warn: { light: "#9a4d00", dark: "#e8a13d" }
  danger: { light: "#bd261f", dark: "#ff6b63" }
  stage: { light: "#111113", dark: "#111113" }
typography:
  body: "InterVar, -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', system-ui, sans-serif"
  mono: "ui-monospace, 'SF Mono', Menlo, monospace"
  weights: [400, 500, 600]
  scale: "title 20/600, section 13/500, body 14/400, row 14/500, meta 12/400"
spacing: [4, 8, 10, 12, 14, 16, 20, 24, 32]
radii:
  control: "8px"
  card: "14px"
  modal: "16px"
  chip: "6px"
icons: "inline Lucide-style SVG · 1.6px stroke · 14/16px · currentColor"
---

# Design System: camera-studio

## North Star
A quiet recording desk: neutral chrome so the live picture, the loop ring and the waveform layers carry all the color, with red only while something is actually recording.

## Chrome vs Moments
- **Chrome (95 %)**: one neutral ramp per theme (light canvas `#f5f5f6`, surface `#ffffff`; dark canvas `#141414`, surface `#1a1a1a`), borders 6.5-13 % opacity, zero card shadows, primary action solid neutral (light dark/white, dark light/dark), status in quiet tinted pills.
- **Moment signature**: the stage (camera preview or loop ring on `#111113`) and the colored layer dots and waveforms; red record state only while filming or recording a loop.

## Token Intent (when to use / never)
- `action-primary`: one solid neutral action per view (Record, Record a loop, Save, Done). Secondary and ghost actions stay quiet.
- `accent`: links, focus ring, selected tab/filter border and selected option dot. Never as a fill on cards, rows or mode buttons.
- `ok` / `warn` / `danger`: real state only (connected, warning, clipping, recording, destructive action), as dot, text or quiet tinted chip.
- `stage` and layer colors `l1`-`l8`: canvas drawing only; never on labels or chrome.

## Controls & Components
- Buttons: 36 px desktop (44 px touch), radius 8, weight 500. Pickers: one theme-matched popover (`.pick` + `.pick-menu`) replacing every native select; keyboard Enter/Space/Arrows/Escape, aria combobox/listbox.
- Segmented controls: neutral recessed track, selected segment gets the raised neutral surface; no blue fill. Toggles stay neutral selected.
- Surfaces: one layer per page region, hairline border, no card-in-card; dialogs are the only elevated layer.
- Copy: sentence case, shortest label that keeps the meaning, metadata separated by commas, no middle-dot chains or em-dashes.

## References Measured (2026-12-28)
- `emoubarak/agentdesk` `DESIGN.md` and commits `7697eff`, `b7d948b`, `a22c8db` (the product-design pass this refonte follows): neutral ramps, picker markup and keyboard model, 44 px touch sizes.
- `openbot-hub/openbot` `packages/brand/src/tokens.css` and `shadcn-ui/ui` `globals.css`: token-only palette, single primary/ink pair, muted foreground for metadata.

## Non-negotiable Don'ts
- Zero raw color or font outside the token blocks (`:root`, `[data-theme]`, dark media block).
- Zero Unicode glyph or emoji as a UI icon; zero native `<select>` or visible file input.
- Zero uppercase + tracked eyebrows, zero weight 800/900, zero em-dash or "A · B · C" chains in UI copy.
- Zero card-in-card, zero colored left stripe, zero shadow on dark cards.
- Text stays readable: muted and faint at least 4.5:1 on canvas and surface in both themes; nothing below 12 px.
