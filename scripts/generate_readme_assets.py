"""
LeetCode Solutions Documentation SVG Asset Generator (Python Standard Library Only).

Generates deterministic, theme-aware (dark & light) SVG assets under assets/readme/:
- banners/title-dark.svg & title-light.svg (1200x180)
- statistics/stats-dark.svg & stats-light.svg (1200x120)
- diagrams/binary-search-dark.svg & binary-search-light.svg (560x140)
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#0F172A",
        "surface": "#1E293B",
        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "amber": "#F59E0B",
        "orange": "#FB923C",
        "border": "rgba(248,250,252,0.12)",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "text": "#0F172A",
        "muted": "#475569",
        "amber": "#D97706",
        "orange": "#EA580C",
        "border": "rgba(15,23,42,0.12)",
    },
}


def compute_stats() -> dict[str, int]:
    prob_dirs = [d for d in ROOT_DIR.iterdir() if d.is_dir() and re.match(r"^\d+", d.name)]
    java_count = sum(1 for d in prob_dirs for _ in d.rglob("*.java"))
    py_count = sum(1 for d in prob_dirs for _ in d.rglob("*.py"))
    return {
        "unique_problems": len(prob_dirs),
        "total_solutions": java_count + py_count,
        "java_solutions": java_count,
        "python_solutions": py_count,
    }


def render_banner(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="lc-title lc-desc">
  <title id="lc-title">LeetCode Solutions — Data Structures &amp; Algorithms</title>
  <desc id="lc-desc">Algorithmic problem-solving dashboard for Shriram0029.</desc>
  <defs>
    <style>
      .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 2px; }}
      .h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 38px; font-weight: 700; letter-spacing: -0.6px; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; }}
    </style>
  </defs>
  <rect width="1200" height="180" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="179" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="24" width="4" height="132" rx="2" fill="{t['amber']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="54" class="tag" fill="{t['amber']}">ALGORITHMS · DATA STRUCTURES · PROBLEM SOLVING</text>
    <text x="0" y="102" class="h1" fill="{t['text']}">LeetCode Solutions</text>
    <text x="0" y="136" class="sub" fill="{t['muted']}">Structured Java and Python implementations organized by problem number and DSA topic.</text>
  </g>

  <!-- Minimal Binary Tree / Complexity Motif -->
  <g transform="translate(980, 36)" fill="none" stroke="{t['amber']}" stroke-width="1.8">
    <line x1="80" y1="22" x2="40" y2="58" stroke-opacity="0.55" />
    <line x1="80" y1="22" x2="120" y2="58" stroke-opacity="0.55" />
    <line x1="40" y1="58" x2="20" y2="92" stroke-opacity="0.4" />
    <line x1="40" y1="58" x2="60" y2="92" stroke-opacity="0.4" />
    <circle cx="80" cy="22" r="9" fill="{t['surface']}" />
    <circle cx="40" cy="58" r="8" fill="{t['surface']}" stroke="{t['orange']}" />
    <circle cx="120" cy="58" r="8" fill="{t['surface']}" />
    <circle cx="20" cy="92" r="6" fill="{t['surface']}" />
    <circle cx="60" cy="92" r="6" fill="{t['surface']}" />
  </g>
</svg>
"""


def render_stats(stats: dict[str, int], t: dict[str, str]) -> str:
    cards = [
        ("UNIQUE PROBLEMS", str(stats["unique_problems"]), "Documented in repo", t["amber"]),
        ("SOLUTION FILES", str(stats["total_solutions"]), "Java & Python total", t["orange"]),
        ("JAVA SOLUTIONS", str(stats["java_solutions"]), "Primary DSA language", t["amber"]),
        ("PYTHON SOLUTIONS", str(stats["python_solutions"]), "Secondary language", t["orange"]),
    ]
    blocks = []
    for i, (lbl, val, sub, acc) in enumerate(cards):
        x = 24 + i * 292
        blocks.append(
            f"""  <g transform="translate({x}, 16)">
    <rect width="276" height="88" rx="8" fill="{t['surface']}" stroke="{t['border']}" />
    <rect x="0" y="16" width="3.5" height="56" rx="1.75" fill="{acc}" />
    <text x="18" y="26" class="s-lbl" fill="{t['muted']}">{lbl}</text>
    <text x="18" y="56" class="s-val" fill="{t['text']}">{val}</text>
    <text x="18" y="75" class="s-sub" fill="{acc}">{sub}</text>
  </g>"""
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120" width="1200" height="120" role="img" aria-labelledby="st-title st-desc">
  <title id="st-title">Repository Problem-Solving Statistics</title>
  <desc id="st-desc">Verified counts of unique problems and solution files in this repository.</desc>
  <defs>
    <style>
      .s-lbl {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1.4px; }}
      .s-val {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 26px; font-weight: 700; }}
      .s-sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12px; font-weight: 500; }}
    </style>
  </defs>
  <rect width="1200" height="120" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="119" rx="9.5" fill="none" stroke="{t['border']}" />
{chr(10).join(blocks)}
</svg>
"""


def main() -> None:
    stats = compute_stats()
    for sub in ("banners", "statistics"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"title-{theme_name}.svg").write_text(render_banner(t), encoding="utf-8")
        (OUT_DIR / "statistics" / f"stats-{theme_name}.svg").write_text(render_stats(stats, t), encoding="utf-8")
    print(f"Generated 4 LeetCode documentation SVGs. Stats: {stats}")


if __name__ == "__main__":
    main()
