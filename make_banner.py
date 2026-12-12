"""Render banner.svg: the gl00m.dev wind-blown Game of Life as a looping SVG.

Same look as the site: 11px grid, 7px squares, hue by cell age, board drifting one cell
downwind per generation, and no squares under the wordmark. Run: python3 make_banner.py
"""

import random
from pathlib import Path

CELL, COLS, ROWS = 11, 76, 18
W, H = COLS * CELL, ROWS * CELL
WARMUP, FRAMES, STEP = 40, 64, 0.22  # generations skipped, generations shown, seconds per generation
HUE_OFFSET, HUE_BUCKETS = 200, 8
# Wordmark box in cells (text drawn at x=30, baseline 120, 72px bold); nothing is drawn inside it.
MASK = (2, 23, 5, 13)  # col0, col1, row0, row1 (exclusive ends)


def masked(c, r):
    return MASK[0] <= c < MASK[1] and MASK[2] <= r < MASK[3]


def step(alive, age):
    nxt, nage = set(), {}
    counts = {}
    for c, r in alive:
        for dc in (-1, 0, 1):
            for dr in (-1, 0, 1):
                if dc or dr:
                    k = ((c + dc) % COLS, (r + dr) % ROWS)
                    counts[k] = counts.get(k, 0) + 1
    for k, n in counts.items():
        if n == 3 or (n == 2 and k in alive):
            nxt.add(k)
    # Wind: the whole board moves one cell to the right after each generation.
    moved = {((c + 1) % COLS, r) for c, r in nxt}
    for c, r in nxt:
        nage[((c + 1) % COLS, r)] = age.get((c, r), 0) + 1
    return moved, nage


def glider(rng):
    c, r = rng.randrange(COLS), rng.randrange(ROWS)
    shape = rng.choice([[(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)], [(1, 0), (0, 1), (0, 2), (1, 2), (2, 2)]])
    return {((c + x) % COLS, (r + y) % ROWS) for x, y in shape}


def main():
    rng = random.Random(7)
    alive = {(c, r) for c in range(COLS) for r in range(ROWS) if rng.random() < 0.28}
    age = {k: 0 for k in alive}
    frames = []
    for gen in range(WARMUP + FRAMES):
        if gen % 6 == 0:  # keep the board alive the way the site's cursor trail does
            for k in glider(rng):
                alive.add(k)
                age.setdefault(k, 0)
        if gen >= WARMUP:
            frames.append({k: age[k] for k in alive if not masked(*k)})
        alive, age = step(alive, age)

    total = FRAMES * STEP
    peak = 100 * STEP / total
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        "<style>",
        f"@keyframes f{{0%{{opacity:0}}{peak:.3f}%{{opacity:1}}{2 * peak:.3f}%{{opacity:0}}100%{{opacity:0}}}}",
        f"g.f{{opacity:0;animation:f {total:.2f}s linear infinite both}}",
        "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:#e6e6e6}",
        "</style>",
        f'<rect width="{W}" height="{H}" fill="#000"/>',
    ]
    for b in range(HUE_BUCKETS):
        hue = (HUE_OFFSET + b * 270 / (HUE_BUCKETS - 1)) % 360
        out.append(f"<style>.h{b}{{fill:hsl({hue:.0f},55%,55%)}}</style>")
    for i, cells in enumerate(frames):
        out.append(f'<g class="f" style="animation-delay:{i * STEP:.2f}s" fill-opacity=".8">')
        buckets = {}
        for (c, r), a in cells.items():
            b = min(a, 30) * (HUE_BUCKETS - 1) // 30
            buckets.setdefault(b, []).append(f"M{c * CELL + 2} {r * CELL + 2}h7v7h-7z")
        for b, parts in sorted(buckets.items()):
            out.append(f'<path class="h{b}" d="{"".join(parts)}"/>')
        out.append("</g>")
    out.append('<text x="30" y="120" font-size="72" font-weight="700" letter-spacing="-1">gl00m</text>')
    out.append("</svg>")
    path = Path(__file__).with_name("banner.svg")
    path.write_text("\n".join(out) + "\n")
    print(f"{path.name}: {path.stat().st_size // 1024} KiB, {FRAMES} frames, {sum(map(len, frames)) // FRAMES} cells/frame")


if __name__ == "__main__":
    main()
