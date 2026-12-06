# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The code board as it is: a row of glossy pegs for every guess, the answer
pins beside it (gold: right place, white ring: right colour, wrong place),
the hidden code on top, and the colours of the game with their names. One
plain SVG - 800 x 500 lying, 480 x 960 standing - no scripts, no filters."""
from xml.sax.saxutils import escape

from .engine import COLOURS

HEX = {"red": "#ef4444", "blue": "#3b82f6", "green": "#22c55e", "yellow": "#facc15",
       "purple": "#a855f7", "orange": "#f97316", "pink": "#f472b6", "white": "#f1f5f9"}
GOLD = "#ffd23f"
BG = "#0d1326"
FONT = "font-family=\"DejaVu Sans, Arial, sans-serif\""


def _defs():
    grads = "".join(
        f'<radialGradient id="p-{c}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/>'
        f'<stop offset="0.25" stop-color="{h}"/><stop offset="1" stop-color="{h}" stop-opacity="0.75"/></radialGradient>'
        for c, h in HEX.items())
    return (f'<defs>{grads}<linearGradient id="board" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#1d2748"/><stop offset="1" stop-color="#111831"/></linearGradient>'
            f'<radialGradient id="glow" cx="50%" cy="0%" r="90%"><stop offset="0" stop-color="#3b4c8f" stop-opacity="0.55"/>'
            f'<stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient></defs>')


def _peg(x, y, r, colour):
    if colour is None:
        return (f'<circle cx="{x}" cy="{y}" r="{r * 0.42:.1f}" fill="#070b18"/>'
                f'<circle cx="{x}" cy="{y}" r="{r * 0.42:.1f}" fill="none" stroke="#2c3866" stroke-width="1.5"/>')
    return (f'<circle cx="{x}" cy="{y + r * 0.12:.1f}" r="{r}" fill="#000" fill-opacity="0.35"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#p-{colour})"/>')


def _hidden(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2a3561"/>'
            f'<text x="{x}" y="{y + r * 0.42:.1f}" text-anchor="middle" font-size="{r * 1.2:.0f}" '
            f'font-weight="bold" fill="#8ea3e8" {FONT}>?</text>')


def _pins(x, y, right, place, pegs, size):
    """The answer pins in a small grid: gold first, then white rings, then empty."""
    cols = (pegs + 1) // 2
    out = []
    for i in range(pegs):
        cx = x + (i % cols) * size * 1.15
        cy = y + (i // cols) * size * 1.15
        if i < right:
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size / 2:.1f}" fill="{GOLD}"/>')
        elif i < right + place:
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size / 2 - 1:.1f}" fill="none" stroke="#f8fafc" stroke-width="2.4"/>')
        else:
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size / 5:.1f}" fill="#2c3866"/>')
    return "".join(out)


def _rows(g, x, y, w, h):
    """Every guess row (and the empty ones still to come), top to bottom."""
    rows = g["max"]
    pegs = g["pegs"]
    step = h / rows
    r = min(step * 0.36, w / (pegs + 3) * 0.36)
    pin = r * 0.72
    out = [f'<rect x="{x}" y="{y - 6}" width="{w}" height="{h + 12}" rx="16" fill="url(#board)" stroke="#2c3866" stroke-width="2"/>']
    guesses = list(g["guesses"])
    pending = g.get("pending")
    for i in range(rows):
        cy = y + step * (i + 0.5)
        out.append(f'<text x="{x + 18}" y="{cy + 5:.1f}" font-size="{min(15, step * 0.4):.0f}" fill="#5b6aa8" {FONT}>{i + 1}</text>')
        if i < len(guesses):
            code, t = guesses[i]["code"], guesses[i]
        elif i == len(guesses) and pending:
            code, t = pending, None
        else:
            code, t = [None] * pegs, None
        if i == len(guesses) and not g.get("over"):
            out.append(f'<rect x="{x + 6}" y="{cy - step / 2 + 2:.1f}" width="{w - 12}" height="{step - 4:.1f}" rx="10" '
                       f'fill="#3b4c8f" fill-opacity="0.25"/>')
        for j, colour in enumerate(code):
            out.append(_peg(round(x + 40 + r * 1.2 + j * r * 2.5, 1), round(cy, 1), round(r, 1), colour))
        if t:
            px = x + 40 + r * 1.2 + pegs * r * 2.5 - r * 0.2
            rows_of_pins = 2
            out.append(_pins(px, cy - pin * 0.58 * (rows_of_pins - 1), t["right"], t["place"], pegs, pin))
    return "".join(out)


def _secret(g, x, y, w, r):
    out = [f'<rect x="{x}" y="{y - r - 10}" width="{w}" height="{2 * r + 20}" rx="14" fill="#0a0f20" stroke="#2c3866" stroke-width="2"/>']
    shown = g["mode"] == "break" and g.get("over")
    for j in range(g["pegs"]):
        cx = round(x + 40 + r * 1.2 + j * r * 2.5, 1)
        if g["mode"] == "break":
            out.append(_peg(cx, y, r, g["secret"][j]) if shown else _hidden(cx, y, r))
        else:
            out.append(_hidden(cx, y, r))
    return "".join(out)


def _legend(g, words, x, y, w, columns):
    palette = COLOURS[:g["colours"]]
    out = []
    col_w = w / columns
    for i, c in enumerate(palette):
        cx = x + (i % columns) * col_w + 16
        cy = y + (i // columns) * 38
        name = escape(words["colours"][c][0])
        out.append(_peg(cx, cy, 12, c))
        out.append(f'<text x="{cx + 22}" y="{cy + 6}" font-size="19" fill="#dbe4ff" {FONT}>{name}</text>')
    return "".join(out)


def _left(g):
    return g["max"] - len(g["guesses"])


def _end(g, words, x, y, w):
    """A banner when the game is over: who cracked it."""
    if not g.get("over"):
        return ""
    you_won = g["over"] == "won"
    text = words.get("panel", {}).get(f'{g["over"]}_{g["mode"]}', "")
    colour = GOLD if you_won else "#8ea3e8"
    return (f'<text x="{x + w / 2}" y="{y}" text-anchor="middle" font-size="26" font-weight="bold" '
            f'fill="{colour}" {FONT}>{escape(text)}</text>')


def compose(g, words, title="CODE BREAKER", portrait=False):
    return _portrait(g, words, title) if portrait else _landscape(g, words, title)


def _header(title, x, y, size):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="bold" letter-spacing="3" fill="{GOLD}" {FONT}>'
            f'{escape(title.upper())}</text>')


def _landscape(g, words, title):
    W, H = 800, 500
    board_w = 440
    r = min(17, (board_w - 120) / (g["pegs"] + 3) * 0.36)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', _defs(),
             f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
             _secret(g, 20, 42, board_w, r),
             _rows(g, 20, 84, board_w, H - 100),
             _header(title, 486, 52, 30)]
    left = _left(g)
    label = words.get("panel", {})
    parts.append(f'<text x="486" y="100" font-size="18" fill="#8ea3e8" {FONT}>{escape(label.get("left", "Guesses left"))}</text>')
    parts.append(f'<text x="486" y="150" font-size="48" font-weight="bold" fill="#f8fafc" {FONT}>{left}</text>')
    parts.append(f'<text x="486" y="196" font-size="18" fill="#8ea3e8" {FONT}>{escape(label.get("colours", "Colours"))}</text>')
    parts.append(_legend(g, words, 486, 226, 300, 2))
    parts.append(_pins_key(486, 400, words))
    parts.append(_end(g, words, 486, 470, 300))
    parts.append("</svg>")
    return "".join(parts)


def _pins_key(x, y, words):
    label = words.get("panel", {})
    return (f'<circle cx="{x + 10}" cy="{y}" r="9" fill="{GOLD}"/>'
            f'<text x="{x + 28}" y="{y + 6}" font-size="16" fill="#dbe4ff" {FONT}>{escape(label.get("right_place", "right place"))}</text>'
            f'<circle cx="{x + 10}" cy="{y + 30}" r="8" fill="none" stroke="#f8fafc" stroke-width="2.4"/>'
            f'<text x="{x + 28}" y="{y + 36}" font-size="16" fill="#dbe4ff" {FONT}>{escape(label.get("wrong_place", "right colour, wrong place"))}</text>')


def _portrait(g, words, title):
    W, H = 480, 960
    r = min(20, 380 / (g["pegs"] + 3) * 0.36)
    label = words.get("panel", {})
    rows = 1 + (g["colours"] + 1) // 2
    legend_h = rows * 38 + 70
    board_top = 150
    board_h = H - board_top - legend_h - 40
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', _defs(),
             f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>',
             _header(title, 24, 50, 28),
             f'<text x="{W - 24}" y="50" text-anchor="end" font-size="30" font-weight="bold" fill="#f8fafc" {FONT}>{_left(g)}</text>',
             f'<text x="{W - 24}" y="72" text-anchor="end" font-size="14" fill="#8ea3e8" {FONT}>{escape(label.get("left", "Guesses left"))}</text>',
             _secret(g, 20, 112, W - 40, r),
             _rows(g, 20, board_top, W - 40, board_h),
             _legend(g, words, 24, H - legend_h + 10, W - 48, 2),
             _pins_key(24, H - 50, words) if not g.get("over") else _end(g, words, 0, H - 30, W),
             "</svg>"]
    return "".join(parts)
