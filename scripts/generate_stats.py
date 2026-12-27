#!/usr/bin/env python3
"""Generate a self-hosted GitHub stats card as an SVG.

Data comes straight from the GitHub REST API using the workflow's
GITHUB_TOKEN, so the README renders without any third-party card service.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get("PROFILE_USERNAME", "ZongAn-W")
OUT_FILE = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"
MAX_REPOS = 100
TOP_LANGUAGES = 5

LANGUAGE_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "C#": "#178600",
    "Dart": "#00B4AB",
    "Java": "#B07219",
    "TeX": "#3D6117",
    "CSS": "#563D7C",
    "HTML": "#E34C26",
    "PowerShell": "#012456",
    "C++": "#F34B7D",
    "C": "#555555",
    "Shell": "#89E051",
    "Jupyter Notebook": "#DA5B0B",
    "Vue": "#41B883",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
    "Rust": "#DEA584",
    "Go": "#00ADD8",
    "MDX": "#FCB32C",
}
FALLBACK_COLORS = ["#7DD3FC", "#FF8A4C", "#A78BFA", "#34D399", "#FBBF24", "#F472B6"]


def api_get(url: str, token: str | None) -> object:
    request = urllib.request.Request(url)
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", f"{USERNAME}-profile-stats")
    request.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    timeout = 30
    last_error: Exception | None = None
    for _ in range(4):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:  # includes HTTPError and timeouts
            last_error = exc
    raise RuntimeError(f"GitHub API request failed: {url}: {last_error}")


def fetch_stats(token: str | None) -> dict:
    user = api_get(f"https://api.github.com/users/{USERNAME}", token)
    repos: list[dict] = []
    for page in range(1, 6):
        batch = api_get(
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?type=owner&sort=updated&per_page={MAX_REPOS}&page={page}",
            token,
        )
        repos.extend(batch)
        if len(batch) < MAX_REPOS:
            break

    public_repos = [repo for repo in repos if not repo.get("fork") and not repo.get("private")]
    language_bytes: dict[str, int] = {}
    for repo in public_repos:
        languages = api_get(f"https://api.github.com/repos/{repo['full_name']}/languages", token)
        if isinstance(languages, dict):
            for name, count in languages.items():
                language_bytes[name] = language_bytes.get(name, 0) + int(count)

    ranked = sorted(language_bytes.items(), key=lambda item: item[1], reverse=True)
    return {
        "repos": int(user.get("public_repos", len(public_repos))),
        "stars": sum(int(repo.get("stargazers_count", 0)) for repo in public_repos),
        "followers": int(user.get("followers", 0)),
        "languages": ranked,
    }


def build_svg(stats: dict) -> str:
    ranked = stats["languages"]
    top = ranked[:TOP_LANGUAGES]
    other = sum(count for _, count in ranked[TOP_LANGUAGES:])
    if other > 0:
        top.append(("Other", other))
    total = sum(count for _, count in top) or 1
    shown = [(name, count, count / total) for name, count in top]

    # stacked bar
    bar_x, bar_y, bar_w, bar_h = 516, 96, 618, 16
    gap = 3.0
    usable = bar_w - gap * max(len(shown) - 1, 0)
    segments = []
    cursor = float(bar_x)
    for index, (name, _, ratio) in enumerate(shown):
        width = max(usable * ratio, 2.0)
        color = LANGUAGE_COLORS.get(name, FALLBACK_COLORS[index % len(FALLBACK_COLORS)])
        segments.append(
            f'<rect x="{cursor:.2f}" y="{bar_y}" width="{width:.2f}" height="{bar_h}" rx="4" fill="{color}"/>'
        )
        cursor += width + gap
    bar_svg = "\n    ".join(segments)

    legend = []
    per_row = 3
    col_w = bar_w / per_row
    for index, (name, _, ratio) in enumerate(shown):
        row, col = divmod(index, per_row)
        x = bar_x + col * col_w
        y = 152 + row * 34
        color = LANGUAGE_COLORS.get(name, FALLBACK_COLORS[index % len(FALLBACK_COLORS)])
        label = escape(name)
        legend.append(
            f'<circle cx="{x + 6}" cy="{y - 5}" r="5" fill="{color}"/>'
            f'<text x="{x + 20}" y="{y}" fill="#e2e8f0" font-size="15" font-weight="600">{label}</text>'
            f'<text x="{x + 20 + len(name) * 9 + 12}" y="{y}" fill="#7b8ba3" font-size="13">'
            f"{ratio * 100:.1f}%</text>"
        )
    legend_svg = "\n    ".join(legend)

    stats_blocks = [
        (56, f"{stats['repos']:,}", "Public repositories"),
        (188, f"{stats['stars']:,}", "Stars earned"),
        (312, f"{stats['followers']:,}", "Followers"),
    ]
    stats_svg = "\n    ".join(
        f'<text x="{x}" y="132" fill="#ffffff" font-size="46" font-weight="800">{value}</text>'
        f'<text x="{x}" y="162" fill="#94a3b8" font-size="14">{label}</text>'
        for x, value, label in stats_blocks
    )
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="240" viewBox="0 0 1200 240" role="img" aria-label="GitHub stats: {stats['repos']} public repositories, {stats['stars']} stars, {stats['followers']} followers">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#060913"/>
      <stop offset="0.55" stop-color="#0b1626"/>
      <stop offset="1" stop-color="#0f2238"/>
    </linearGradient>
    <radialGradient id="warmGlow" cx="0.86" cy="0.1" r="0.55">
      <stop offset="0" stop-color="#ff8a4c" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#ff8a4c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="coolGlow" cx="0.08" cy="0.1" r="0.6">
      <stop offset="0" stop-color="#38bdf8" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="240" rx="22" fill="url(#bg)"/>
  <rect width="1200" height="240" rx="22" fill="url(#warmGlow)"/>
  <rect width="1200" height="240" rx="22" fill="url(#coolGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="238.5" rx="22" fill="none" stroke="#94a3b8" stroke-opacity="0.22" stroke-width="1.5"/>
  <g font-family="'Segoe UI', 'Helvetica Neue', Arial, sans-serif">
    <text x="56" y="55" fill="#7dd3fc" font-size="14" font-weight="600" letter-spacing="4">BY THE NUMBERS</text>
    {stats_svg}
    <line x1="466" y1="44" x2="466" y2="196" stroke="#94a3b8" stroke-opacity="0.22" stroke-width="1.5"/>
    <text x="516" y="55" fill="#7dd3fc" font-size="14" font-weight="600" letter-spacing="4">MOST USED LANGUAGES</text>
    {bar_svg}
    {legend_svg}
    <text x="1134" y="212" fill="#52627a" font-size="12" text-anchor="end">updated {updated} · by code bytes</text>
  </g>
</svg>
"""


def main() -> int:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    stats = fetch_stats(token)
    svg = build_svg(stats)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(svg, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_FILE} ({len(svg)} chars); languages: {stats['languages'][:8]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
