from math import atan2
from itertools import combinations

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


with open("day3/input", "r") as f:
    rows = [line.rstrip("\n") for line in f]

trees = {
    (row, col)
    for row, line in enumerate(rows)
    for col, cell in enumerate(line)
    if cell == "#"
}


def find_squares(points):
    """Find squares by indexing occupied columns per row, then probe corners in O(1)."""
    columns_by_row = {}
    for row, col in points:
        columns_by_row.setdefault(row, set()).add(col)

    squares = set()
    # Each unordered pair is considered once. A nested loop over all ordered
    # pairs would do twice the work and generate the same candidate squares.
    for (r1, c1), (r2, c2) in combinations(points, 2):
        dr, dc = r2 - r1, c2 - c1
        for pr, pc in ((-dc, dr), (dc, -dr)):
            r3, c3 = r1 + pr, c1 + pc
            r4, c4 = r2 + pr, c2 + pc
            if c3 not in columns_by_row.get(r3, ()):
                continue
            if c4 in columns_by_row.get(r4, ()):
                squares.add(tuple(sorted(((r1, c1), (r2, c2), (r3, c3), (r4, c4)))))
    return sorted(squares)


squares = find_squares(trees)
print(f"Squares found: {len(squares)}")
# Keep the complete result for the count, but animate a representative subset
# so a dense input does not produce tens of thousands of slow redraws.
MAX_ANIMATED_SQUARES = 250
if len(squares) > MAX_ANIMATED_SQUARES:
    step = (len(squares) - 1) / (MAX_ANIMATED_SQUARES - 1)
    animated_squares = [squares[round(i * step)] for i in range(MAX_ANIMATED_SQUARES)]
else:
    animated_squares = squares


def animate_squares():
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor("#10151d")
    ax.set_facecolor("#10151d")
    tree_rows = [r for r, _ in trees]
    tree_cols = [c for _, c in trees]
    ax.scatter(tree_cols, tree_rows, s=13, color="#536b62", alpha=0.48, label="Trees", zorder=2)
    ax.set_xlim(-0.5, max(map(len, rows), default=1) - 0.5)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_aspect("equal")
    ax.set_xlabel("COLUMN", color="#9aabba", labelpad=10)
    ax.set_ylabel("ROW", color="#9aabba", labelpad=10)
    ax.tick_params(colors="#8291a3")
    ax.grid(color="#8291a3", alpha=0.13, linewidth=0.7)
    for spine in ax.spines.values():
        spine.set_color("#354252")
    ax.legend(loc="upper right", facecolor="#18212b", edgecolor="#354252", labelcolor="#cbd5e1")

    title = ax.set_title("DAY 3 · PART 2", color="#f4f7fb", fontsize=17, fontweight="bold", pad=18)
    status = ax.text(
        0.02, 0.97, f"{len(trees):,} trees detected", transform=ax.transAxes,
        color="#9aabba", fontsize=10, va="top",
    )
    counter = ax.text(
        0.98, 0.97, "", transform=ax.transAxes, color="#f4f7fb",
        fontsize=12, fontweight="bold", ha="right", va="top",
    )
    progress_bg = ax.plot([0.02, 0.98], [0.025, 0.025], transform=ax.transAxes,
                          color="#354252", linewidth=4, solid_capstyle="round", clip_on=False)[0]
    progress = ax.plot([0.02, 0.02], [0.025, 0.025], transform=ax.transAxes,
                       color="#45d6b5", linewidth=4, solid_capstyle="round", clip_on=False)[0]
    edge, = ax.plot([], [], color="#45d6b5", linewidth=3, solid_capstyle="round", zorder=4)
    corners = ax.scatter([], [], s=95, color="#ffd166", edgecolors="#fff3c4", linewidths=1.2, zorder=5)
    glow = ax.scatter([], [], s=230, color="#45d6b5", alpha=0.14, zorder=3)

    # One frame per selected square keeps playback responsive on dense maps.
    total_frames = max(1, len(animated_squares))

    def update(frame):
        if not animated_squares:
            status.set_text("No squares found")
            counter.set_text("0 / 0")
            return [title, status, counter, progress, edge, corners, glow]

        square_index = frame % len(animated_squares)
        square = animated_squares[square_index]
        center_r = sum(p[0] for p in square) / 4
        center_c = sum(p[1] for p in square) / 4
        ordered = sorted(square, key=lambda p: atan2(p[0] - center_r, p[1] - center_c))
        closed = ordered + [ordered[0]]

        edge.set_data([p[1] for p in closed], [p[0] for p in closed])
        corner_xy = [(p[1], p[0]) for p in square]
        corners.set_offsets(corner_xy)
        glow.set_offsets(corner_xy)
        side_length = ((ordered[0][0] - ordered[1][0]) ** 2 + (ordered[0][1] - ordered[1][1]) ** 2) ** 0.5
        status.set_text(f"Square side length · {side_length:.1f} cells")
        counter.set_text(f"{square_index + 1:03d} / {len(animated_squares):03d} · of {len(squares):,}")
        fraction = (frame + 1) / total_frames
        progress.set_data([0.02, 0.02 + 0.96 * fraction], [0.025, 0.025])
        return [title, status, counter, progress, edge, corners, glow]

    animation = FuncAnimation(
        fig,
        update,
        frames=total_frames,
        interval=60,
        repeat=True,
        blit=False,
    )
    fig._square_animation = animation
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    animate_squares()
