"""Commit-fed Game of Life banner. Run once a day (see .github/workflows/life.yml).

Each run steps the board one generation, then drops a cell for every contribution made the
previous day. A dead board reseeds from the last year's contribution calendar.
Needs GH_TOKEN; writes state.json and banner.svg.
"""

import datetime as dt
import json
import os
import random
import urllib.request
from pathlib import Path

USER = "gl00mt1t4n"
CELL, COLS, ROWS = 11, 76, 18
W, H = COLS * CELL, ROWS * CELL
MASK = (2, 23, 5, 13)  # wordmark box in cells: col0, col1, row0, row1 (exclusive); nothing lives here
GEN_MASK = (COLS - 6, COLS, ROWS - 2, ROWS)  # bottom-right corner for 'gen N' label
CAL_COL, CAL_ROW = COLS - 53, 5  # the calendar's 53 weeks x 7 days sit right of the wordmark
MIN_ALIVE, MAX_DROP = 25, 60
HERE = Path(__file__).parent


def masked(c, r):
    return (MASK[0] <= c < MASK[1] and MASK[2] <= r < MASK[3]) or (GEN_MASK[0] <= c < GEN_MASK[1] and GEN_MASK[2] <= r < GEN_MASK[3])


def calendar():
    query = '{user(login:"%s"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount weekday}}}}}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query}).encode(),
                                 {"Authorization": f"bearer {os.environ['GH_TOKEN']}"})
    weeks = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(c, d["weekday"], d["date"], d["contributionCount"]) for c, wk in enumerate(weeks) for d in wk["contributionDays"]]


def step(age):
    counts = {}
    for c, r in age:
        for dc in (-1, 0, 1):
            for dr in (-1, 0, 1):
                if dc or dr:
                    k = ((c + dc) % COLS, (r + dr) % ROWS)
                    counts[k] = counts.get(k, 0) + 1
    return {k: age.get(k, -1) + 1 for k, n in counts.items() if (n == 3 or (n == 2 and k in age)) and not masked(*k)}


def main():
    days = calendar()
    state_path = HERE / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {"generation": 0, "cells": []}
    age = {(c, r): a for c, r, a in state["cells"]}

    age = step(age)
    yesterday = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    commits = next((n for _, _, d, n in days if d == yesterday), 0)
    rng = random.Random(yesterday)
    for _ in range(min(commits, MAX_DROP)):
        k = (rng.randrange(COLS), rng.randrange(ROWS))
        if not masked(*k):
            age.setdefault(k, 0)

    if len(age) < MIN_ALIVE:  # extinct: replant the year of commits
        age = {(CAL_COL + c, CAL_ROW + r): 0 for c, r, _, n in days if n}

    state = {"generation": state["generation"] + 1, "updated": dt.date.today().isoformat(), "fed": commits,
             "cells": sorted([c, r, a] for (c, r), a in age.items())}
    state_path.write_text(json.dumps(state) + "\n")
    render(age, state["generation"])


def render(age, generation):
    font = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
    paths = {}
    for (c, r), a in age.items():
        paths.setdefault(min(a, 28) // 4, []).append(f"M{c * CELL + 2} {r * CELL + 2}h7v7h-7z")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
           f'<rect width="{W}" height="{H}" fill="#000"/>']
    for b, parts in sorted(paths.items()):  # hue drifts with age, like gl00m.dev
        out.append(f'<path fill="hsl({(190 + b * 34) % 360},55%,58%)" fill-opacity=".85" d="{"".join(parts)}"/>')
    out.append(f'<text x="30" y="120" font-family="{font}" font-size="72" font-weight="700" letter-spacing="-1" fill="#e6e6e6">gl00m</text>')
    out.append(f'<text x="{W - 10}" y="{H - 8}" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="10" fill="#555">gen {generation}</text>')
    out.append("</svg>")
    (HERE / "banner.svg").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
