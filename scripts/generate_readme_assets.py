"""
LeetCode Solutions Documentation SVG Asset Generator (Python Standard Library Only).

Generates deterministic, theme-aware (dark & light) SVG assets under assets/readme/:
- banners/title-dark.svg & title-light.svg (1200x180)
- statistics/stats-dark.svg & stats-light.svg (1200x120)
- statistics/lang-dark.svg & lang-light.svg (1200x90)
- cards/topic-<slug>-dark.svg & light.svg (380x116) for 6 major DSA topics
"""

from __future__ import annotations

import html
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
        "border": "rgba(248,250,252,0.14)",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "text": "#0F172A",
        "muted": "#475569",
        "amber": "#D97706",
        "orange": "#EA580C",
        "border": "rgba(15,23,42,0.14)",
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


def parse_topic_counts() -> dict[str, int]:
    readme = (ROOT_DIR / "README.md").read_text(encoding="utf-8")
    counts: dict[str, int] = {}
    current_topic: str | None = None
    for line in readme.splitlines():
        if line.startswith("## "):
            current_topic = line[3:].strip()
            counts.setdefault(current_topic, 0)
        elif current_topic and line.startswith("| ["):
            counts[current_topic] += 1
    return counts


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
    <text x="18" y="26" class="s-lbl" fill="{t['muted']}">{html.escape(lbl)}</text>
    <text x="18" y="56" class="s-val" fill="{t['text']}">{html.escape(val)}</text>
    <text x="18" y="75" class="s-sub" fill="{acc}">{html.escape(sub)}</text>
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


def render_lang_dist(stats: dict[str, int], t: dict[str, str]) -> str:
    total = max(1, stats["total_solutions"])
    java_pct = round((stats["java_solutions"] / total) * 100, 1)
    py_pct = round((stats["python_solutions"] / total) * 100, 1)
    bar_w = 1136
    java_w = max(8, int((stats["java_solutions"] / total) * bar_w))
    py_w = max(8, bar_w - java_w - 4)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 86" width="1200" height="86" role="img" aria-labelledby="lg-title lg-desc">
  <title id="lg-title">Solution Language Distribution</title>
  <desc id="lg-desc">Java ({java_pct}%) and Python ({py_pct}%) solution file distribution.</desc>
  <defs>
    <style>
      .l-lbl {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1.4px; }}
      .l-txt {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 13px; font-weight: 500; }}
    </style>
  </defs>
  <rect width="1200" height="86" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <text x="28" y="26" class="l-lbl" fill="{t['muted']}">LANGUAGE DISTRIBUTION (BY SOLUTION FILE COUNT)</text>
  <rect x="28" y="38" width="{java_w}" height="12" rx="3" fill="{t['amber']}" />
  <rect x="{28 + java_w + 4}" y="38" width="{py_w}" height="12" rx="3" fill="{t['orange']}" />
  <circle cx="34" cy="68" r="4.5" fill="{t['amber']}" />
  <text x="46" y="72" class="l-txt" fill="{t['text']}">Java: {stats['java_solutions']} ({java_pct}%)</text>
  <circle cx="214" cy="68" r="4.5" fill="{t['orange']}" />
  <text x="226" y="72" class="l-txt" fill="{t['text']}">Python: {stats['python_solutions']} ({py_pct}%)</text>
</svg>
"""


TOPIC_SPECS = [
    ("array", "Array", "Indexed contiguous elements", lambda t: (
        f'<rect x="284" y="34" width="16" height="16" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="304" y="34" width="16" height="16" rx="2" fill="{t["amber"]}" fill-opacity="0.25" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="324" y="34" width="16" height="16" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="344" y="34" width="16" height="16" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.4"/>'
    )),
    ("hash-table", "Hash Table", "Key-value bucket mapping", lambda t: (
        f'<rect x="284" y="28" width="22" height="14" rx="2" fill="none" stroke="{t["orange"]}" stroke-width="1.4"/>'
        f'<line x1="306" y1="35" x2="334" y2="35" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="334" y="28" width="26" height="14" rx="2" fill="{t["amber"]}" fill-opacity="0.2" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="284" y="50" width="22" height="14" rx="2" fill="none" stroke="{t["orange"]}" stroke-width="1.4"/>'
        f'<line x1="306" y1="57" x2="334" y2="57" stroke="{t["amber"]}" stroke-width="1.4"/>'
        f'<rect x="334" y="50" width="26" height="14" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.4"/>'
    )),
    ("dynamic-programming", "Dynamic Programming", "State transition matrix", lambda t: (
        f'<rect x="288" y="28" width="18" height="18" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.3"/>'
        f'<rect x="310" y="28" width="18" height="18" rx="2" fill="{t["amber"]}" fill-opacity="0.2" stroke="{t["amber"]}" stroke-width="1.3"/>'
        f'<rect x="288" y="50" width="18" height="18" rx="2" fill="{t["orange"]}" fill-opacity="0.2" stroke="{t["orange"]}" stroke-width="1.3"/>'
        f'<rect x="310" y="50" width="18" height="18" rx="2" fill="{t["amber"]}" fill-opacity="0.45" stroke="{t["amber"]}" stroke-width="1.5"/>'
    )),
    ("two-pointers", "Two Pointers", "Converging index traversal", lambda t: (
        f'<line x1="284" y1="46" x2="360" y2="46" stroke="{t["muted"]}" stroke-opacity="0.45" stroke-width="2"/>'
        f'<circle cx="294" cy="46" r="5" fill="{t["amber"]}"><animate attributeName="cx" values="294;314;294" dur="3.5s" repeatCount="indefinite"/></circle>'
        f'<circle cx="350" cy="46" r="5" fill="{t["orange"]}"><animate attributeName="cx" values="350;330;350" dur="3.5s" repeatCount="indefinite"/></circle>'
    )),
    ("binary-search", "Binary Search", "Logarithmic midpoint search", lambda t: (
        f'<rect x="284" y="38" width="14" height="14" rx="2" fill="none" stroke="{t["muted"]}" stroke-opacity="0.5"/>'
        f'<rect x="301" y="38" width="14" height="14" rx="2" fill="none" stroke="{t["muted"]}" stroke-opacity="0.5"/>'
        f'<rect x="318" y="36" width="18" height="18" rx="2" fill="{t["amber"]}" fill-opacity="0.3" stroke="{t["amber"]}" stroke-width="1.6"><animate attributeName="opacity" values="0.5;1;0.5" dur="2.8s" repeatCount="indefinite"/></rect>'
        f'<rect x="339" y="38" width="14" height="14" rx="2" fill="none" stroke="{t["muted"]}" stroke-opacity="0.5"/>'
    )),
    ("tree", "Tree", "Hierarchical node branching", lambda t: (
        f'<line x1="322" y1="30" x2="300" y2="54" stroke="{t["muted"]}" stroke-width="1.4"/>'
        f'<line x1="322" y1="30" x2="344" y2="54" stroke="{t["muted"]}" stroke-width="1.4"/>'
        f'<circle cx="322" cy="30" r="6" fill="{t["surface"]}" stroke="{t["amber"]}" stroke-width="1.6"/>'
        f'<circle cx="300" cy="54" r="5" fill="{t["surface"]}" stroke="{t["orange"]}" stroke-width="1.6"/>'
        f'<circle cx="344" cy="54" r="5" fill="{t["surface"]}" stroke="{t["amber"]}" stroke-width="1.6"/>'
    )),
]


def render_topic_card(slug: str, name: str, sub: str, count: int, icon_fn, t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 108" width="380" height="108" role="img" aria-labelledby="tp-title tp-desc">
  <title id="tp-title">{html.escape(name)} ({count} problems)</title>
  <desc id="tp-desc">{html.escape(sub)} — {count} documented problems.</desc>
  <defs>
    <style>
      .tp-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; font-weight: 700; }}
      .tp-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12px; }}
      .tp-c {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 700; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="379" height="107" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <rect x="0" y="16" width="3.5" height="76" rx="1.75" fill="{t['amber']}" />
  <text x="20" y="34" class="tp-h" fill="{t['text']}">{html.escape(name)}</text>
  <text x="20" y="54" class="tp-s" fill="{t['muted']}">{html.escape(sub)}</text>
  <text x="20" y="84" class="tp-c" fill="{t['orange']}">{count} PROBLEMS →</text>
  {icon_fn(t)}
</svg>
"""


def main() -> None:
    stats = compute_stats()
    topic_counts = parse_topic_counts()
    for sub in ("banners", "statistics", "cards"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)

    count = 0
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"title-{theme_name}.svg").write_text(render_banner(t), encoding="utf-8")
        (OUT_DIR / "statistics" / f"stats-{theme_name}.svg").write_text(render_stats(stats, t), encoding="utf-8")
        (OUT_DIR / "statistics" / f"lang-{theme_name}.svg").write_text(render_lang_dist(stats, t), encoding="utf-8")
        count += 3
        for slug, name, sub, icon_fn in TOPIC_SPECS:
            c = topic_counts.get(name, 0)
            (OUT_DIR / "cards" / f"topic-{slug}-{theme_name}.svg").write_text(
                render_topic_card(slug, name, sub, c, icon_fn, t), encoding="utf-8"
            )
            count += 1
    print(f"Generated {count} LeetCode documentation SVGs. Stats: {stats}")


if __name__ == "__main__":
    main()
