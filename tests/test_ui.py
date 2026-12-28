"""Static checks on the two interfaces of camera-studio (Camera app and Pixel camera panel): no native selects,
neutral token-only chrome with readable contrast, theme pickers with a keyboard model, switch rows, SVG icons,
touch sizes, and every existing control still present."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app/web"
OBS = ROOT / "obs"
APP_HTML = (APP / "index.html").read_text()
APP_JS = (APP / "camera.js").read_text()
APP_CSS = (APP / "camera.css").read_text()
OBS_HTML = (OBS / "pixel-panel.html").read_text()
OBS_CSS = (OBS / "panel.css").read_text()
UI = (APP / "ui.css").read_text()
ALL = {"app html": APP_HTML, "app js": APP_JS, "app css": APP_CSS, "app ui": UI,
       "panel html": OBS_HTML, "panel css": OBS_CSS, "panel ui": (OBS / "ui.css").read_text()}


def tokens(text):
    """Token map from a CSS block (light = before the dark block, dark = the [data-theme] block)."""
    out = {}
    for m in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", text):
        out[m.group(1)] = m.group(2).strip()
    return out


LIGHT = tokens(UI.split(':root[data-theme="dark"]')[0])
DARK = tokens(UI.split(':root[data-theme="dark"]')[1].split("@media")[0])


def lum(hex_):
    r, g, b = [int(hex_.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def blend(rgba, base):
    nums = re.findall(r"[\d.]+", rgba)
    r, g, b, a = [float(x) for x in nums[:4]]
    fr = [int(base.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    out = [round(fr[i] * (1 - a) + (r, g, b)[i] * a) for i in range(3)]
    return "#" + "".join(f"{x:02x}" for x in out)


class TokensAndContrast(unittest.TestCase):
    def test_shared_ui_css_is_identical(self):
        self.assertEqual(UI, (OBS / "ui.css").read_text(), "app/web/ui.css and obs/ui.css must stay identical")

    def test_design_contract_documented(self):
        self.assertIn("# Product: camera-studio", (ROOT / "PRODUCT.md").read_text())
        d = (ROOT / "DESIGN.md").read_text()
        for key in ("#f5f5f6", "#141414", "bg-canvas", "text-secondary", "action-primary", "stage"):
            self.assertIn(key, d)
        self.assertIn('--bg:#f5f5f6', UI)
        self.assertIn('--bg:#141414', UI)
        self.assertIn("--stage-bg:#111113", UI)

    def test_no_raw_colour_outside_token_declarations(self):
        literal = re.compile(r"(#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\()")
        for name, text in ALL.items():
            if not name.endswith("css"):
                continue
            for i, line in enumerate(text.splitlines(), 1):
                s = line.strip()
                if not s or s.startswith(("/*", "*")) or s.startswith("--") or re.match(r"^--[\w-]+\s*:", s):
                    continue
                if "data:image" in line or "interVar" in line:
                    continue
                code = re.sub(r"/\*.*?\*/", "", line)
                self.assertIsNone(literal.search(code), f"{name}:{i} raw colour outside tokens: {line}")
            self.assertNotIn("background:#000", text.replace(" ", ""), name)
        self.assertNotIn("#000000", UI.replace("--", ""))

    def test_text_and_status_contrast_in_both_themes(self):
        for theme, tok in (("light", LIGHT), ("dark", DARK)):
            for bg in ("bg", "card"):
                for fg in ("text", "muted", "faint"):
                    c = contrast(tok[fg], tok[bg])
                    self.assertGreaterEqual(c, 4.5, f"{theme} {fg} on {bg}: {c:.2f}")
            for state, chip in (("ok", "okb"), ("warn", "warnb"), ("danger", "badb"), ("run", "runb")):
                c = contrast(tok[state], blend(tok[chip], tok["card"]))
                self.assertGreaterEqual(c, 4.5, f"{theme} {state} on {chip}: {c:.2f}")
            self.assertGreaterEqual(contrast(tok["action-ink"], tok["action"]), 7)
            self.assertGreaterEqual(contrast(tok["accent"], tok["card"]), 4.5, f"{theme} accent on card")
            self.assertGreaterEqual(contrast(tok["accent"], tok["bg"]), 3, f"{theme} focus accent on canvas")

    def test_no_text_below_12px(self):
        sizes = []
        for name, text in ALL.items():
            if not name.endswith(("css",)):
                continue
            for m in re.finditer(r"font(?:-size)?\s*:\s*[^;}]*?(\d+(?:\.\d+)?)px", text):
                sizes.append((name, float(m.group(1))))
        self.assertTrue(sizes)
        for name, size in sizes:
            self.assertGreaterEqual(size, 12, f"{name} declares {size}px text")

    def test_no_heavy_or_tracked_uppercase_or_layout_motion(self):
        for name, text in ALL.items():
            if not name.endswith("css"):
                continue
            flat = re.sub(r"\s+", "", text)
            self.assertNotIn("font-weight:800", flat)
            self.assertNotIn("font-weight:900", flat)
            self.assertNotIn("text-transform:uppercase", flat)
            self.assertNotIn("transition:all", flat)
            self.assertIsNone(re.search(r"transition:[^;}]*\b(width|height|top|left|right|bottom|margin|padding)\b", text), name)
            self.assertNotIn("border-left:4px", flat)


class ControlsAndStates(unittest.TestCase):
    def test_no_native_select_or_visible_file_input(self):
        for name in ("app html", "panel html"):
            self.assertNotIn("<select", ALL[name].lower(), name)
            self.assertNotIn('type="checkbox"', ALL[name], name)
            self.assertNotIn('type="file"', ALL[name], name)

    def test_pickers_replace_every_select_with_keyboard_model(self):
        for html, ids in ((APP_HTML, ("cam", "cam2", "mic", "mic2", "out")),
                          (OBS_HTML, ("s-phone", "s-camera", "s-size", "s-mic"))):
            self.assertEqual(html.count('role="combobox"'), len(ids))
            for i in ids:
                self.assertRegex(html, rf'<button[^>]+id="{i}"[^>]+role="combobox"[^>]+aria-haspopup="listbox"[^>]+aria-expanded="false"', i)
                self.assertRegex(html, rf'id="{i}"[\s\S]{{0,320}}class="pv"', i)
        for src in (APP_JS, OBS_HTML):
            for need in ('role", "listbox"', 'class="pick-opt"', "ArrowDown", "ArrowUp", "Escape", '"Enter"', "aria-selected", "aria-activedescendant"):
                self.assertIn(need, src)
            self.assertRegex(src, r"focus\(\{preventScroll:\s*true\}\)")
            self.assertIn("aria-expanded", src)

    def test_switch_rows_are_44px_buttons_with_aria_checked(self):
        self.assertEqual(APP_HTML.count('role="switch"'), 4)
        self.assertEqual(OBS_HTML.count('role="switch"'), 2)
        for html in (APP_HTML, OBS_HTML):
            self.assertIn('aria-checked="false"', html)
        self.assertIn("switch-row", UI)
        self.assertIn("min-height:44px", UI)
        self.assertIn('aria-checked', APP_JS)
        self.assertIn("swSet", OBS_HTML)

    def test_icon_set_is_single_stroke_svg_with_no_unicode_icon_or_em_dash(self):
        self.assertRegex(UI, r"svg\{[^}]*stroke-width:1\.6")
        for name in ("app html", "panel html"):
            svgs = re.findall(r"<svg[^>]*>", ALL[name])
            self.assertGreaterEqual(len(svgs), 6, name)
            for tag in svgs:
                self.assertIn('viewBox="0 0 24 24"', tag)
        banned = "✕✖✗✘⋯⋮🔔▸▾▹▻◀▶⚡🚀✨🎉🔥💡🎯📌🛠⚙🔍👁"
        for name, text in ALL.items():
            if name.endswith(("js", "html")):
                for ch in banned:
                    self.assertNotIn(ch, text, f"{name} uses icon glyph {ch!r}")
                self.assertNotIn("—", text, f"{name} has an em-dash")
                self.assertNotIn(" · ", text, f"{name} has a middle-dot chain")

    def test_touch_targets_and_reduced_motion(self):
        for css in (UI, APP_CSS, OBS_CSS):
            self.assertIn("prefers-reduced-motion", css)
        self.assertIn("@media (pointer:coarse)", UI)
        self.assertRegex(UI, r"@media \(pointer:coarse\)\{[\s\S]*min-height:44px")
        self.assertIn("pointer:coarse", APP_CSS)

    def test_meter_and_states_do_not_animate_width(self):
        self.assertIn("scaleX(", OBS_HTML)
        self.assertNotIn(".style.width", OBS_HTML)
        self.assertIn("transform:scaleX(0)", OBS_CSS)
        self.assertIn('id="offtext"', APP_HTML)
        self.assertIn('id="offretry"', APP_HTML)
        self.assertIn("Retry", APP_JS)
        self.assertIn("Connection to the computer lost", APP_JS)
        self.assertIn('id="empty"', APP_HTML)
        self.assertIn('id="oldtakes"', APP_HTML)
        self.assertIn('id="lose"', APP_HTML)


class NothingLost(unittest.TestCase):
    APP_IDS = ("tab-camera", "tab-loop", "pauseb", "markb", "film", "gear", "banner", "pic", "nocam", "ring", "camtext",
               "rectag", "cam", "mic", "gain", "gainv", "gain2", "gainv2", "p-camera", "p-loop", "row2", "cam2", "swap", "adj",
               "dir", "takes", "oldtakes", "bigfilm", "out", "save", "open", "tempo", "layers",
               "loopvol", "micvol", "hint", "press", "play", "undo", "clear", "toasts", "off", "d-settings", "d-calibrate",
               "d-measure", "d-take", "d-open", "tk-name", "tk-info", "tk-media", "tk-dl", "tk-trash", "tk-show", "saved",
               "soundwhy", "mic2", "d0", "d1", "bmeas", "measwhy", "bcal", "lat", "latinfo", "room", "l-d0", "l-d1", "lv2")
    PANEL_IDS = ("view-main", "view-settings", "b-vertical", "b-horizontal", "off", "l-quarter", "l-flip", "l-mirror", "obs",
                 "phone", "mic", "open-settings", "back", "s-err", "welcome", "wiz", "wiz-n", "s-phone", "h-phone", "s-camera",
                 "h-camera", "s-size", "s-mic", "h-mic", "seg-gain", "s-ns", "s-lim", "test", "h-test", "test-out", "test-img",
                 "test-meter", "test-bar", "test-db", "test-notes", "s-ok", "save", "wiz-nav", "wiz-back", "wiz-next", "refresh",
                 "message")

    def test_camera_app_controls_and_commands_kept(self):
        for i in self.APP_IDS:
            self.assertIn(f'id="{i}"', APP_HTML, f"missing #{i}")
        for sw in ("metronome", "loopfilm", "countin", "monitor"):
            self.assertIn(f'data-sw="{sw}"', APP_HTML)
        for num in ("bpm", "beats", "bars"):
            self.assertIn(f'data-num="{num}"', APP_HTML)
        for token in ("toggle_play", "show_take", "trash_take", "set_camdelay", "set_lat", "set_gain", "show_dir", "calibrate", "measure",
                      "mute_n", "Backspace", "Delete", "PageDown", "Digit[1-9]", "VisibilityObserver" if False else "visibilitychange"):
            self.assertIn(token, APP_JS, token)

    def test_panel_controls_and_endpoints_kept(self):
        for i in self.PANEL_IDS:
            self.assertIn(f'id="{i}"', OBS_HTML, f"missing #{i}")
        for need in ('fetch("state"', 'fetch("cmd/" + b.dataset.cmd', 'fetch("api/devices"', 'fetch("api/config"', 'fetch("api/test"',
                     'fetch("version"', "mic_presets", "wifi_rotation", "auto_on", "canvas", "first_run"):
            self.assertIn(need, OBS_HTML, need)


if __name__ == "__main__":
    unittest.main()
