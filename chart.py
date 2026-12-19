"""Small, dependency-free figure of conditional table counts."""
import csv


def write_chart(out):
    with (out / "unassigned.csv").open(encoding="utf-8", newline="") as f:
        grid = [[int(x) for x in line[2:]] for line in list(csv.reader(f))[1:]]
    fig = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="938" height="330" viewBox="0 0 938 330"'
        ' role="img" aria-labelledby="title desc">',
        '<title id="title">Which fourth-group counts are possible?</title>',
        '<desc id="desc">The columns show unassigned studies in the overlap. All three answers '
        'remain possible from two to nine. Zero forces zero and eleven forces two. '
        'Cells count feasible tables.</desc>',
        '<rect width="938" height="330" rx="12" fill="#f4f7fa"/>',
        '<g font-family="DejaVu Sans,Arial,sans-serif" fill="#162840">',
        '<text x="24" y="39" font-size="22" font-weight="bold">How many fourth-group '
        'studies were outside marker selection?</text>',
        '<text x="24" y="75" font-size="16">Each entry counts feasible tables. A dash means the '
        'combination is impossible under the stated bounds.</text>',
        '<g font-size="16" fill="#3d556c" font-weight="bold">',
        '<text x="24" y="112">D outside</text>',
        '<text x="175" y="112">Unassigned studies among the 11 that overlap</text>',
        '</g><g font-size="18" text-anchor="middle">',
    ]
    for u, column in enumerate(grid):
        x = 203 + 62 * u
        fig.append(f'<text x="{x}" y="145">{u}</text>')
        for d, count in enumerate(column):
            y = 160 + d * 50
            bg = "#dce4eb" if not count else "#bce7e0" if count < 5 else "#2d7778" if count < 11 else "#134b60"
            fg = "#142d43" if count < 5 else "white"
            fig.append(f'<rect x="{x-29}" y="{y}" width="58" height="45" rx="4" fill="{bg}"/>')
            fig.append(f'<text x="{x}" y="{y+29}" fill="{fg}">{count or "–"}</text>')
    for d, label in enumerate(("0 studies", "1 study", "2 studies")):
        fig.append(f'<text x="24" y="{189 + d*50}" text-anchor="start">{label}</text>')
    fig.append("</g></g></svg>")
    (out / "bounds.svg").write_bytes(("\n".join(fig) + "\n").encode("utf-8"))
