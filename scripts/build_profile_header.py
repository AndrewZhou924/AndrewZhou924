"""Build the profile's original, dependency-free SVG headers."""

from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def header(dark: bool, mobile: bool) -> str:
    width, height = (600, 270) if mobile else (1200, 260)
    background = "#101820" if dark else "#F4F7FA"
    foreground = "#F2F6FA" if dark else "#172B3D"
    secondary = "#B5C3D0" if dark else "#526273"
    border = "#2B3C4A" if dark else "#DCE4EA"
    colors = ("#F07883", "#80B9F3", "#6ECEA2") if dark else ("#9D1A29", "#15538C", "#07643E")
    title = "Zhanke (Andrew) Zhou"
    description = "Trustworthy machine reasoning with foundation models for scientific discovery."
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="title description">',
        f'  <title id="title">{title}</title>',
        f'  <desc id="description">{description}</desc>',
        f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="{background}" stroke="{border}"/>',
        '  <g font-family="Arial, Helvetica, sans-serif">',
    ]
    if mobile:
        parts.extend([
            f'    <text x="30" y="45" font-size="15" letter-spacing="1.8" fill="{secondary}">TRUSTWORTHY MACHINE REASONING</text>',
            f'    <text x="28" y="110" font-size="46" font-weight="700" fill="{foreground}">{title}</text>',
            f'    <text x="30" y="159" font-size="24" fill="{secondary}">Foundation models</text>',
            f'    <text x="30" y="193" font-size="24" fill="{secondary}">for scientific discovery</text>',
        ])
        positions = [(30, "METHODOLOGY"), (235, "EVALUATION"), (418, "APPLICATION")]
        for (x, label), color in zip(positions, colors):
            parts.append(f'    <text x="{x}" y="240" font-size="16" font-weight="700" letter-spacing="0.7" fill="{color}">{label}</text>')
    else:
        parts.extend([
            f'    <text x="40" y="48" font-size="17" letter-spacing="2" fill="{secondary}">TRUSTWORTHY MACHINE REASONING</text>',
            f'    <text x="37" y="117" font-size="56" font-weight="700" fill="{foreground}">{title}</text>',
            f'    <text x="40" y="164" font-size="25" fill="{secondary}">Foundation models for scientific discovery</text>',
        ])
        positions = [(40, "METHODOLOGY"), (262, "EVALUATION"), (458, "APPLICATION")]
        for (x, label), color in zip(positions, colors):
            parts.append(f'    <text x="{x}" y="219" font-size="16" font-weight="700" letter-spacing="1" fill="{color}">{label}</text>')
        # Three connected nodes echo the execution, evaluation, and improvement loop.
        parts.extend([
            f'    <path d="M920 70 L1080 130 L920 190 Z" fill="none" stroke="{border}" stroke-width="2"/>',
            f'    <path d="M945 70 A83 83 0 0 1 1007 218" fill="none" stroke="{border}" stroke-width="2"/>',
        ])
        for (x, y), color in zip([(920, 70), (1080, 130), (920, 190)], colors):
            parts.append(f'    <circle cx="{x}" cy="{y}" r="27" fill="{background}" stroke="{color}" stroke-width="3"/>')
            parts.append(f'    <circle cx="{x}" cy="{y}" r="7" fill="{color}"/>')
    parts.extend(['  </g>', '</svg>', ''])
    return "\n".join(parts)


if __name__ == "__main__":
    for dark in (False, True):
        for mobile in (False, True):
            variant = ("mobile-" if mobile else "") + ("dark" if dark else "light")
            (ASSETS / f"profile-header-{variant}.svg").write_text(header(dark, mobile), encoding="utf-8")
