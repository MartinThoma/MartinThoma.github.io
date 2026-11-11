"""
Schematic ApacheBench (ab) response-time chart for content/2011-09-22-benchmarking-php.md.

ab prints "Percentage of the requests served within a certain time (ms)"; this
draws that curve: few slow requests make a long tail, so mean and median differ
from the maximum. The numbers are illustrative, close to the article's ~1.2 ms.

    python scripts/ab_percentile_chart.py   # writes images/2011/09/benchmarking-php-ab-percentiles.svg
"""

from pathlib import Path

OUT = Path("images/2011/09/benchmarking-php-ab-percentiles.svg")
W, H = 960, 540
X0, X1, Y0, Y1 = 110, 900, 450, 110  # plot box: x left/right, y bottom/top
YMAX = 8.0

# percentile -> response time in ms (schematic)
CURVE = [
    (0, 0.95), (10, 1.02), (20, 1.06), (30, 1.09), (40, 1.11), (50, 1.13), (60, 1.15),
    (70, 1.18), (80, 1.22), (90, 1.31), (95, 1.52), (98, 2.05), (99, 2.6), (99.6, 4.1), (100, 7.2),
]
MEAN = 1.16


def px(p: float) -> float:
    return X0 + (X1 - X0) * p / 100


def py(ms: float) -> float:
    return Y0 - (Y0 - Y1) * ms / YMAX


def main() -> None:
    pts = " ".join(f"{px(p):.1f},{py(v):.1f}" for p, v in CURVE)
    area = f"{px(0):.1f},{py(0):.1f} {pts} {px(100):.1f},{py(0):.1f}"
    grid = []
    for ms in range(0, 9, 2):
        y = py(ms)
        grid.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" class="grid"/>')
        grid.append(f'<text x="{X0 - 12}" y="{y + 5:.1f}" text-anchor="end" class="tick">{ms}</text>')
    for p in (0, 25, 50, 75, 100):
        grid.append(f'<text x="{px(p):.1f}" y="{Y0 + 26}" text-anchor="middle" class="tick">{p} %</text>')

    def mark(p: float, v: float, label: str, dx: float, dy: float, anchor: str) -> str:
        x, y = px(p), py(v)
        return (
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" class="dot"/>'
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy + (10 if dy else 0):.1f}" class="leader"/>'
            f'<text x="{x + dx + {"end": -6, "start": 6}.get(anchor, 0):.1f}" y="{y + dy + (0 if dy else 5):.1f}" text-anchor="{anchor}" class="note">{label}</text>'
        )

    marks = [
        mark(50, 1.13, "median: half of the requests take ≤ 1.13 ms", 0, -95, "middle"),
        mark(95, 1.52, "95 %: ≤ 1.5 ms", -60, -70, "end"),
        mark(100, 7.2, "slowest request: 7.2 ms", -40, 0, "end"),
    ]
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">ApacheBench response times</title>
<desc id="d">Schematic chart of ab output: response time in milliseconds over the percentage of requests. The curve stays flat around 1.1 ms up to 90 percent and rises steeply in the last percent to 7.2 ms; the mean time per request is 1.16 ms.</desc>
<style>
.sans{{font-family:ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif}}
.mono{{font-family:ui-monospace, "SF Mono", Menlo, Consolas, "DejaVu Sans Mono", monospace}}
.bg{{fill:#ffffff}} .grid{{stroke:#e3e7ed;stroke-width:1}} .axis{{stroke:#9aa3ae;stroke-width:1.5}}
.tick{{fill:#5b6573;font-size:16px}} .lab{{fill:#5b6573;font-size:16px}} .ttl{{fill:#1f2630;font-size:22px;font-weight:600}}
.cmd{{fill:#1f2630;font-size:18px}} .line{{fill:none;stroke:#3b7dd8;stroke-width:3;stroke-linejoin:round}}
.area{{fill:#3b7dd8;opacity:.12}} .dot{{fill:#3b7dd8;stroke:#ffffff;stroke-width:2.5}}
.leader{{stroke:#9aa3ae;stroke-width:1.5}} .note{{fill:#1f2630;font-size:17px}}
.mean{{stroke:#d6504a;stroke-width:2;stroke-dasharray:8 6}} .meantxt{{fill:#b8403b;font-size:17px}}
@media (prefers-color-scheme: dark){{
.bg{{fill:#1b1f27}} .grid{{stroke:#2c3340}} .axis{{stroke:#6f7888}}
.tick,.lab{{fill:#a7b0bd}} .ttl,.cmd,.note{{fill:#e9edf2}} .line{{stroke:#6aa5f0}} .area{{fill:#6aa5f0;opacity:.16}}
.dot{{fill:#6aa5f0;stroke:#1b1f27}} .leader{{stroke:#6f7888}} .mean{{stroke:#f08a84}} .meantxt{{fill:#f08a84}}
}}
</style>
<rect width="{W}" height="{H}" class="bg"/>
<g class="sans">
<text x="{X0 - 70}" y="44" class="ttl">Percentage of the requests served within a certain time</text>
<text x="{X0 - 70}" y="76" class="mono cmd">$ ab -n 1000 -c 1 localhost/empty.php</text>
{''.join(grid)}
<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" class="axis"/>
<text x="{(X0 + X1) / 2}" y="{Y0 + 56}" text-anchor="middle" class="lab">share of the 1000 requests, sorted from fastest to slowest</text>
<text transform="translate({X0 - 52} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" class="lab">response time (ms)</text>
<polygon points="{area}" class="area"/>
<polyline points="{pts}" class="line"/>
<line x1="{X0}" y1="{py(MEAN):.1f}" x2="{X1}" y2="{py(MEAN):.1f}" class="mean"/>
<text x="{X0 + 10}" y="{py(MEAN) + 26:.1f}" class="meantxt">mean “Time per request”: 1.16 ms</text>
{''.join(marks)}
</g>
</svg>
"""
    OUT.write_text(svg, encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
