"""Build the profile's SVG identity, navigation, and research accents.

All artwork is local, deterministic, and dependency-free. Official logo paths
are embedded unchanged in both header layouts; their source files stay intact.
"""

from html import escape
from pathlib import Path
import re


ASSETS = Path(__file__).resolve().parents[1] / "assets"
FONT = "Arial, Helvetica, sans-serif"
HEADER_FONT = "Avenir Next, Avenir, Trebuchet MS, sans-serif"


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


def text(x, y, value, size, color, weight=400, extra="", font=FONT):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>'


def logo(key, x, y, size):
    source = (ASSETS / f"{key}-logo.svg").read_text(encoding="utf-8")
    paths = "".join(re.findall(r"<path\b[^>]*?/>", source))
    if not paths:
        raise ValueError(f"No official vector paths found: {key}")
    return f'<g transform="translate({x},{y}) scale({size / 1254})">{paths}</g>'


def system_marks(p, mobile):
    positions = [100, 300, 500] if mobile else [800, 960, 1120]
    y, radius, size = (280, 32, 46) if mobile else (82, 26, 38)
    left, right, bottom = (36, 564, 414) if mobile else (748, 1172, 196)
    green = p["colors"][2]
    out = [
        f'<path d="M{positions[2]+radius} {y}H{right-14}Q{right} {y} {right} {y+14}V{bottom-14}Q{right} {bottom} {right-14} {bottom}H{left+14}Q{left} {bottom} {left} {bottom-14}V{y+14}Q{left} {y} {left+14} {y}H{positions[0]-radius} M{positions[0]-radius-6} {y-4}L{positions[0]-radius} {y}L{positions[0]-radius-6} {y+4}" fill="none" stroke="{green}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    for start, end in zip(positions, positions[1:]):
        x1, x2 = start + radius + 14, end - radius - 14
        out.append(f'<path d="M{x1} {y}H{x2} M{x2-5} {y-4}L{x2} {y}L{x2-5} {y+4}" fill="none" stroke="{p["muted"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')
    for x, key, name, label, color in zip(
        positions,
        ["alphaapollo", "alphadiana", "alphahebe"],
        ["AlphaApollo", "AlphaDiana", "AlphaHebe"],
        ["Reason", "Measure", "Improve"],
        p["colors"],
    ):
        out.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="#FFFFFF" stroke="{p["line"]}" stroke-width="1.25"/>')
        out.append(logo(key, x-size/2, y-size/2, size))
        out.append(text(x, y+66 if mobile else y+58, label, 28 if mobile else 24, color, 500, 'text-anchor="middle"', font=HEADER_FONT))
        out.append(text(x, y+98 if mobile else y+85, name, 20 if mobile else 16, p["muted"], 400, 'text-anchor="middle"', font=HEADER_FONT))
    return out


def header(dark, mobile):
    p = dict(
        bg="#13242C" if dark else "#F7F9F7",
        ink="#E5EEEB" if dark else "#243C40",
        muted="#A1B5B6" if dark else "#647C7B",
        line="#38535C" if dark else "#D4E0D8",
        colors=("#E8A0A6", "#8DBBDC", "#93C9B0") if dark else ("#A45662", "#467A9F", "#3F8064"),
    )
    width, height = (600, 444) if mobile else (1200, 232)
    out = svg_start(width, height, "Trustworthy Machine Reasoning with Foundation Models", "Reason with AlphaApollo. Measure with AlphaDiana. Improve with AlphaHebe.")
    out.append(f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="22" fill="{p["bg"]}" stroke="{p["line"]}"/>')
    if mobile:
        out += [
            text(32, 42, "Research topic", 19, p["muted"], font=HEADER_FONT),
            text(32, 100, "Trustworthy Machine", 38, p["ink"], 500, font=HEADER_FONT),
            text(32, 153, "Reasoning with", 38, p["ink"], 500, font=HEADER_FONT),
            text(32, 206, "Foundation Models", 38, p["ink"], 500, font=HEADER_FONT),
        ]
    else:
        out += [
            text(42, 51, "Research topic", 18, p["muted"], font=HEADER_FONT),
            text(42, 108, "Trustworthy Machine Reasoning", 38, p["ink"], 500, font=HEADER_FONT),
            text(42, 161, "with Foundation Models", 38, p["ink"], 500, font=HEADER_FONT),
            f'<path d="M710 36V196" stroke="{p["line"]}" stroke-width="1"/>',
        ]
    out += system_marks(p, mobile)
    out += ['</svg>', '']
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
