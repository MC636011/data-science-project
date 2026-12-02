"""Generate compact web-readable SVG figures for the Semester Project.

This self-contained script preserves the key quantitative evidence from the
submitted Semester Project archive without committing large binary outputs. Run it
from the repository root to regenerate the three SVG figures used on GitHub Pages.
"""

from pathlib import Path
from xml.sax.saxutils import escape

PROJECT_DIR = Path(__file__).resolve().parent
IMAGE_DIR = PROJECT_DIR / "images"
IMAGE_DIR.mkdir(exist_ok=True)

FRONTIER_POINTS = [
    (6.175, 0.49), (4.73, 0.613), (4.404, 0.737), (4.225, 0.86),
    (4.106, 0.984), (4.036, 1.107), (4.013, 1.231), (4.033, 1.354),
    (4.091, 1.478), (4.181, 1.601), (4.298, 1.725), (4.439, 1.848),
    (4.615, 1.972), (4.836, 2.095), (5.097, 2.218), (5.588, 2.342),
    (6.535, 2.441),
]

METRICS = {
    "Equal Weight": {"vol": 4.874, "ret": 1.657, "sharpe": 0.793, "color": "#2563eb", "mark": "circle"},
    "Max Sharpe": {"vol": 5.177, "ret": 2.250, "sharpe": 1.143, "color": "#dc2626", "mark": "star"},
    "Min Variance": {"vol": 4.013, "ret": 1.234, "sharpe": 0.597, "color": "#059669", "mark": "diamond"},
}

WEIGHTS = [
    ("BRTI", 11.11, 55.97, 19.80), ("EICH", 11.11, 9.00, 1.03),
    ("HDBK", 11.11, 0.00, 18.90), ("HLL", 11.11, 0.00, 37.80),
    ("LART", 11.11, 0.00, 2.74), ("RELI", 11.11, 0.00, 6.23),
    ("SUN", 11.11, 13.49, 13.50), ("TISC", 11.11, 5.21, 0.00),
    ("TITN", 11.11, 16.33, 0.00),
]


def write_svg(name, body, width, height):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" fill="white"/>{body}</svg>'
    path = IMAGE_DIR / name
    path.write_text(svg, encoding="utf-8")
    print(f"wrote {path}")


def axes(x0, y0, x1, y1, xlabel, ylabel):
    return (
        f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#334155" stroke-width="1.5"/>'
        f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#334155" stroke-width="1.5"/>'
        f'<text x="{(x0+x1)/2}" y="{y0+42}" text-anchor="middle" font-family="Arial" font-size="13" fill="#334155">{escape(xlabel)}</text>'
        f'<text x="22" y="{(y0+y1)/2}" text-anchor="middle" font-family="Arial" font-size="13" fill="#334155" transform="rotate(-90 22 {(y0+y1)/2})">{escape(ylabel)}</text>'
    )


def plot_efficient_frontier():
    xmin, xmax = min(v for v, _ in FRONTIER_POINTS) - 0.5, max(v for v, _ in FRONTIER_POINTS) + 0.8
    ymin, ymax = min(r for _, r in FRONTIER_POINTS) - 0.3, max(r for _, r in FRONTIER_POINTS) + 0.4
    x0, y0, x1, y1 = 72, 330, 700, 50
    sx = lambda v: x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    sy = lambda r: y0 - (r - ymin) / (ymax - ymin) * (y0 - y1)
    pts = " ".join(f"{sx(v):.1f},{sy(r):.1f}" for v, r in FRONTIER_POINTS)
    body = '<text x="385" y="28" text-anchor="middle" font-family="Arial" font-size="18" font-weight="bold" fill="#0f172a">Opportunity set and efficient frontier</text>'
    body += axes(x0, y0, x1, y1, "Monthly volatility (%)", "Mean monthly return (%)")
    body += f'<polyline points="{pts}" fill="none" stroke="#0f172a" stroke-width="2.5"/>'
    for label, m in METRICS.items():
        x, y = sx(m["vol"]), sy(m["ret"])
        if m["mark"] == "star":
            body += f'<path d="M {x} {y-9} L {x+2.5} {y-2.5} L {x+9} {y-2.5} L {x+4} {y+2} L {x+6} {y+9} L {x} {y+5} L {x-6} {y+9} L {x-4} {y+2} L {x-9} {y-2.5} L {x-2.5} {y-2.5} Z" fill="{m["color"]}"/>'
        elif m["mark"] == "diamond":
            body += f'<polygon points="{x},{y-8} {x+8},{y} {x},{y+8} {x-8},{y}" fill="{m["color"]}"/>'
        else:
            body += f'<circle cx="{x}" cy="{y}" r="7" fill="{m["color"]}"/>'
        body += f'<text x="{x+12}" y="{y+4}" font-family="Arial" font-size="12" fill="#0f172a">{escape(label)}</text>'
    body += '<text x="72" y="386" font-family="Arial" font-size="12" fill="#64748b">Compact frontier curve; the submitted archive also contains 20,000 Monte Carlo simulations.</text>'
    write_svg("efficient_frontier.svg", body, 760, 410)


def plot_weights():
    width, height, left, bottom, top = 820, 390, 70, 320, 55
    maxv = 60.0
    colors = ["#2563eb", "#dc2626", "#059669"]
    labels = ["Equal Weight", "Max Sharpe", "Min Variance"]
    body = '<text x="410" y="28" text-anchor="middle" font-family="Arial" font-size="18" font-weight="bold" fill="#0f172a">Portfolio weights by allocation rule</text>'
    body += axes(left, bottom, 780, top, "Asset", "Allocation (%)")
    slot = (780-left)/len(WEIGHTS)
    barw = slot*0.22
    for i, (asset, ew, ms, mv) in enumerate(WEIGHTS):
        cx = left + slot*(i+0.5)
        for j, v in enumerate([ew, ms, mv]):
            h = v/maxv*(bottom-top)
            x = cx+(j-1)*barw
            y = bottom-h
            body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{barw-2:.1f}" height="{h:.1f}" fill="{colors[j]}"/>'
            body += f'<text x="{x+barw/2:.1f}" y="{y-4:.1f}" text-anchor="middle" font-family="Arial" font-size="9" fill="#334155">{v:.1f}</text>'
        body += f'<text x="{cx:.1f}" y="344" text-anchor="middle" font-family="Arial" font-size="12" fill="#334155">{escape(asset)}</text>'
    lx = 185
    for j, lab in enumerate(labels):
        body += f'<rect x="{lx+j*155}" y="360" width="14" height="14" fill="{colors[j]}"/><text x="{lx+j*155+20}" y="372" font-family="Arial" font-size="12" fill="#334155">{escape(lab)}</text>'
    write_svg("portfolio_weights.svg", body, width, height)


def plot_sharpe():
    width, height, left, bottom, top = 640, 390, 75, 320, 60
    maxv = max(m["sharpe"] for m in METRICS.values())*1.25
    body = '<text x="320" y="30" text-anchor="middle" font-family="Arial" font-size="18" font-weight="bold" fill="#0f172a">Annualized Sharpe ratio</text>'
    body += axes(left, bottom, 590, top, "Portfolio", "Annualized Sharpe")
    slot = (590-left)/len(METRICS)
    for i, (label, m) in enumerate(METRICS.items()):
        v = m["sharpe"]
        h = v/maxv*(bottom-top)
        x = left+slot*(i+0.35)
        w = slot*0.42
        y = bottom-h
        body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{m["color"]}"/>'
        body += f'<text x="{x+w/2:.1f}" y="{y-8:.1f}" text-anchor="middle" font-family="Arial" font-size="13" font-weight="bold" fill="#0f172a">{v:.3f}</text>'
        body += f'<text x="{x+w/2:.1f}" y="344" text-anchor="middle" font-family="Arial" font-size="12" fill="#334155">{escape(label)}</text>'
    write_svg("sharpe_comparison.svg", body, width, height)


if __name__ == "__main__":
    plot_efficient_frontier()
    plot_weights()
    plot_sharpe()
    print("Semester Project SVG summary figures generated successfully.")
