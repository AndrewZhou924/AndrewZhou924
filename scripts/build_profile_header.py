"""Build the profile's SVG identity, navigation, and research accents.

All artwork is local, deterministic, and dependency-free. Official logo paths
are embedded unchanged in the desktop header; their source files stay intact.
"""

from html import escape
from pathlib import Path
import re


ASSETS = Path(__file__).resolve().parents[1] / "assets"
FONT = "Arial, Helvetica, sans-serif"


def palette(dark):
    return dict(
        bg="#0C1825" if dark else "#F7FAFC",
        end="#142C3C" if dark else "#EAF2F8",
        ink="#F1F6FA" if dark else "#172B3D",
        muted="#A9BECF" if dark else "#536B7E",
        line="#294557" if dark else "#D3E0E9",
        panel="#112331" if dark else "#F1F6FA",
        colors=("#F27D8C", "#7AB9F4", "#68D2AA") if dark else ("#A82942", "#1865A8", "#097955"),
    )


def svg_start(width, height, title, description=""):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="description">{escape(description or title)}</desc>',
    ]


def text(x, y, value, size, color, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>'


def logo(key, x, y, size):
    source = (ASSETS / f"{key}-logo.svg").read_text(encoding="utf-8")
    paths = "".join(re.findall(r"<path\b[^>]*?/>", source))
    if not paths:
        raise ValueError(f"No official vector paths found: {key}")
    return f'<g transform="translate({x},{y}) scale({size / 1254})">{paths}</g>'


def orbit(p, mobile):
    if mobile:
        cx, cy, r = 470, 210, 66
        nodes = [(470, 144), (527, 243), (413, 243)]
    else:
        cx, cy, r = 986, 180, 124
        nodes = [(986, 56), (1093, 242), (879, 242)]
    out = [
        f'<circle cx="{cx}" cy="{cy}" r="{r + 25}" fill="none" stroke="{p["line"]}" stroke-dasharray="2 10"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r - 28}" fill="none" stroke="{p["line"]}"/>',
    ]
    for i in range(3):
        x1, y1 = nodes[i]
        x2, y2 = nodes[(i + 1) % 3]
        out.append(f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="{p["colors"][i]}" stroke-width="2" opacity=".65"/>')
    for i, ((x, y), key) in enumerate(zip(nodes, ["alphaapollo", "alphadiana", "alphahebe"])):
        color = p["colors"][i]
        if mobile:
            out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{color}"/>')
            out.append(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{color}" opacity=".3"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="34" fill="#FFFFFF" stroke="{color}" stroke-width="2"/>')
            out.append(logo(key, x-23, y-23, 46))
    return out


def header(dark, mobile):
    p = palette(dark)
    width, height = (600, 390) if mobile else (1200, 360)
    out = svg_start(width, height, "Zhanke (Andrew) Zhou", "Trustworthy machine reasoning. Reason. Verify. Improve. Foundation models for scientific discovery.")
    out += [
        f'<defs><linearGradient id="background"><stop stop-color="{p["bg"]}"/><stop offset="1" stop-color="{p["end"]}"/></linearGradient><clipPath id="frame"><rect x="1" y="1" width="{width-2}" height="{height-2}" rx="22"/></clipPath></defs>',
        f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="22" fill="url(#background)" stroke="{p["line"]}"/>',
        '<g clip-path="url(#frame)">',
    ]
    if not mobile:
        for x in range(796, 1190, 26):
            for y in range(20, 340, 26):
                out.append(f'<circle cx="{x}" cy="{y}" r="1" fill="{p["muted"]}" opacity=".16"/>')
    out += orbit(p, mobile)
    if mobile:
        out += [
            text(30, 42, "TRUSTWORTHY MACHINE REASONING", 15, p["muted"], 600, 'letter-spacing="1.3"'),
            text(28, 104, "Zhanke (Andrew) Zhou", 46, p["ink"], 700, 'letter-spacing="-1.5"'),
            text(30, 171, "Reason. Verify.", 38, p["ink"], 700, 'letter-spacing="-1"'),
            text(30, 218, "Improve.", 38, p["ink"], 700, 'letter-spacing="-1"'),
            text(30, 278, "Foundation models", 24, p["muted"]),
            text(30, 311, "for scientific discovery", 24, p["muted"]),
        ]
        positions = [(30, "METHODOLOGY"), (229, "EVALUATION"), (410, "APPLICATION")]
        y = 357
    else:
        out += [
            text(48, 54, "TRUSTWORTHY MACHINE REASONING", 18, p["muted"], 600, 'letter-spacing="2"'),
            text(44, 134, "Zhanke (Andrew) Zhou", 64, p["ink"], 700, 'letter-spacing="-2"'),
            text(48, 209, "Reason. Verify. Improve.", 40, p["ink"], 700, 'letter-spacing="-1"'),
            text(48, 257, "Foundation models for scientific discovery", 25, p["muted"]),
        ]
        positions = [(48, "METHODOLOGY"), (278, "EVALUATION"), (476, "APPLICATION")]
        y = 321
    for (x, label), color in zip(positions, p["colors"]):
        out.append(f'<rect x="{x}" y="{y-14}" width="3" height="16" rx="1.5" fill="{color}"/>')
        out.append(text(x+12, y, label, 15, color, 700, 'letter-spacing=".7"'))
    out += ['</g>', '</svg>', '']
    return "\n".join(out)


def button(kind, dark):
    p = palette(dark)
    label, width = {"website": ("Website", 108), "scholar": ("Google Scholar", 148), "email": ("Email", 88)}[kind]
    out = svg_start(width, 38, label)
    out.append(f'<rect x=".5" y=".5" width="{width-1}" height="37" rx="10" fill="{p["panel"]}" stroke="{p["line"]}"/>')
    out.append(f'<g stroke="{p["muted"]}" stroke-width="1.4" fill="none" stroke-linecap="round" stroke-linejoin="round">')
    if kind == "website":
        out += ['<circle cx="19" cy="19" r="7.5"/>', '<ellipse cx="19" cy="19" rx="3.5" ry="7.5"/>', '<path d="M11.5 19h15"/>']
    elif kind == "scholar":
        out += ['<path d="M10 17l9-5 9 5-9 5z M14 20v5q5 3 10 0v-5 M28 17v9"/>']
    else:
        out += ['<rect x="11" y="13" width="16" height="12" rx="2"/>', '<path d="M12 14l7 6 7-6"/>']
    out += ['</g>', text(35, 24, label, 13, p["ink"], 600), '</svg>', '']
    return "\n".join(out)


TOPICS = {
    "methodology": ("01", "How to conduct trustworthy reasoning and solve problems?", ["How to conduct trustworthy", "reasoning and solve problems?"]),
    "evaluation": ("02", "Where is the boundary of reasoning capabilities, and why?", ["Where is the boundary of", "reasoning capabilities, and why?"]),
    "application": ("03", "How to boost scientific discovery and solve real-world problems?", ["How to boost scientific discovery", "and solve real-world problems?"]),
}


def topic(key, dark, mobile):
    p = palette(dark)
    index = list(TOPICS).index(key)
    number, question, lines = TOPICS[key]
    color = p["colors"][index]
    width, height = (600, 148) if mobile else (1200, 116)
    out = svg_start(width, height, question)
    out += [
        f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="12" fill="{p["panel"]}" stroke="{p["line"]}"/>',
        f'<rect x="1" y="18" width="5" height="{height-36}" rx="2.5" fill="{color}"/>',
        text(width-120, height-14, number, 100, color, 700, 'opacity=".10"'),
    ]
    if mobile:
        out += [text(28, 60, lines[0], 29, p["ink"], 600), text(28, 103, lines[1], 29, p["ink"], 600)]
    else:
        out.append(text(32, 70, question, 29, p["ink"], 600))
    out += ['</svg>', '']
    return "\n".join(out)


if __name__ == "__main__":
    for dark in (False, True):
        theme = "dark" if dark else "light"
        for mobile in (False, True):
            variant = ("mobile-" if mobile else "") + theme
            (ASSETS / f"profile-header-{variant}.svg").write_text(header(dark, mobile), encoding="utf-8")
            for key in TOPICS:
                (ASSETS / f"research-{key}-{variant}.svg").write_text(topic(key, dark, mobile), encoding="utf-8")
        for key in ("website", "scholar", "email"):
            (ASSETS / f"link-{key}-{theme}.svg").write_text(button(key, dark), encoding="utf-8")
