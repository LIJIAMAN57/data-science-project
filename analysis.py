"""Reproduce the Rio 2016 country summary used by Activity 9.02.

The notebook sums each athlete's gold, silver, and bronze flags by country.
This script starts from that country table, so the public repository does not
need the athlete-level file (names and dates of birth).
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "rio2016_country_medals.csv"
FIG = ROOT / "figures"


def load_countries():
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    countries = []
    for row in rows:
        countries.append(
            {
                "nationality": row["nationality"],
                "num_athletes": int(row["num_athletes"]),
                "total_medals": int(row["total_medals"]),
            }
        )
    return countries


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs) ** 0.5
    dy = sum((y - my) ** 2 for y in ys) ** 0.5
    return num / (dx * dy)


def svg_scatter(countries):
    width, height = 760, 520
    left, right, top, bottom = 80, 30, 50, 70
    plot_w, plot_h = width - left - right, height - top - bottom
    max_x = max(c["total_medals"] for c in countries)
    max_y = max(c["num_athletes"] for c in countries)

    def x_px(value):
        return left + value / max_x * plot_w

    def y_px(value):
        return top + plot_h - value / max_y * plot_h

    circles = []
    for country in countries:
        circles.append(
            f'<circle cx="{x_px(country["total_medals"]):.1f}" '
            f'cy="{y_px(country["num_athletes"]):.1f}" r="5" '
            f'fill="#2c3e86" fill-opacity="0.55">'
            f'<title>{country["nationality"]}: {country["num_athletes"]} athletes, '
            f'{country["total_medals"]} medal flags</title></circle>'
        )
    x_ticks = []
    for tick in range(0, max_x + 1, 40):
        x_ticks.append(
            f'<line x1="{x_px(tick):.1f}" y1="{top}" x2="{x_px(tick):.1f}" y2="{top + plot_h}" stroke="#e6e6e6"/>'
            f'<text x="{x_px(tick):.1f}" y="{top + plot_h + 22}" text-anchor="middle" font-size="13" fill="#333">{tick}</text>'
        )
    y_ticks = []
    for tick in range(0, max_y + 1, 100):
        y_ticks.append(
            f'<line x1="{left}" y1="{y_px(tick):.1f}" x2="{left + plot_w}" y2="{y_px(tick):.1f}" stroke="#e6e6e6"/>'
            f'<text x="{left - 10}" y="{y_px(tick) + 4:.1f}" text-anchor="end" font-size="13" fill="#333">{tick}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="white"/>
  <text x="{width / 2}" y="28" text-anchor="middle" font-size="18" font-family="Arial, sans-serif" fill="#222">Rio Olympics 2016 - Medal comparison</text>
  {''.join(y_ticks)}
  {''.join(x_ticks)}
  <line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#333"/>
  <line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#333"/>
  {''.join(circles)}
  <text x="{left + plot_w / 2}" y="{height - 16}" text-anchor="middle" font-size="14" font-family="Arial, sans-serif">Number of medals (sum of athlete medal flags, count)</text>
  <text x="22" y="{top + plot_h / 2}" text-anchor="middle" font-size="14" font-family="Arial, sans-serif" transform="rotate(-90 22 {top + plot_h / 2})">Number of athletes (count)</text>
</svg>
'''


def svg_bar(countries):
    top10 = sorted(countries, key=lambda c: c["total_medals"], reverse=True)[:10]
    width, height = 760, 520
    left, right, top, bottom = 70, 40, 50, 60
    plot_w, plot_h = width - left - right, height - top - bottom
    max_x = max(c["total_medals"] for c in top10)
    bar_h = plot_w and plot_h / len(top10) * 0.62
    gap = plot_h / len(top10)
    bars = []
    for index, country in enumerate(top10):
        y = top + index * gap + (gap - bar_h) / 2
        bar_w = country["total_medals"] / max_x * plot_w
        bars.append(
            f'<text x="{left - 10}" y="{y + bar_h / 2 + 4:.1f}" text-anchor="end" font-size="14" font-family="Arial, sans-serif" fill="#222">{country["nationality"]}</text>'
            f'<rect x="{left}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" fill="#2c3e86"/>'
            f'<text x="{left + bar_w + 8:.1f}" y="{y + bar_h / 2 + 4:.1f}" font-size="13" font-family="Arial, sans-serif" fill="#333">{country["total_medals"]}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="white"/>
  <text x="{width / 2}" y="28" text-anchor="middle" font-size="18" font-family="Arial, sans-serif" fill="#222">Top 10 countries by summed athlete medal flags, Rio 2016</text>
  {''.join(bars)}
  <text x="{left + plot_w / 2}" y="{height - 18}" text-anchor="middle" font-size="14" font-family="Arial, sans-serif">Sum of athlete medal flags (count)</text>
</svg>
'''


def main():
    countries = load_countries()
    xs = [c["num_athletes"] for c in countries]
    ys = [c["total_medals"] for c in countries]
    correlation = pearson(xs, ys)
    largest = max(countries, key=lambda c: c["num_athletes"])
    zero = sum(1 for c in countries if c["total_medals"] == 0)
    FIG.mkdir(exist_ok=True)
    (FIG / "athletes_vs_medal_flags.svg").write_text(svg_scatter(countries), encoding="utf-8")
    (FIG / "top10_medal_flags.svg").write_text(svg_bar(countries), encoding="utf-8")
    print(f"Countries: {len(countries)}")
    print(f"Countries with zero summed medal flags: {zero}")
    print(
        f"Largest delegation: {largest['nationality']} "
        f"({largest['num_athletes']} athletes, {largest['total_medals']} medal flags)"
    )
    print(f"Pearson correlation (athletes, medal flags): {correlation:.3f}")
    print("Wrote figures/athletes_vs_medal_flags.svg")
    print("Wrote figures/top10_medal_flags.svg")


if __name__ == "__main__":
    main()
