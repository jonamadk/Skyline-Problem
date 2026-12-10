# CS8045 - Advanced Analysis of Algorithms, Fall 2026 - Assignment 2
# The Skyline Problem - drawing the skyline.

#----------------------------------------------------------------------------
#                           Team and Authorship
#----------------------------------------------------------------------------
#   Name: Kushal Subedi, Email: ksubedi1@students.kennesaw.edu
#   Name: Manoj Adhikari, Email: madhikar@students.kennesaw.edu
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# Drawing the skyline (ONLY FOR VISUALIZATION, NOT PART OF THE ALGORITHM or O(N LOG N) WORK)
# ---------------------------------------------------------------------------
# This file is not run on its own. main.py finds the skyline first, then calls
# these functions to save two pictures of it in the Outputs folder:
#   textual_outputN.txt - draw_text(): the skyline drawn with '#' characters
#   visual_outputN.svg  - draw_svg():  an image (open in any web browser): every
#                         building as a light blue box, the skyline as a thick
#                         red outline on top
#
# A skyline is the list main.py produces: [(h, x), ...] sorted by x, meaning
# "from x on, the outline is at height h". A building is (H, Lx, Rx).
# The drawing runs after find_skyline() and is not part of the O(n log n) work.
# Only the Python standard library is used.
#-----------------------------------------------------------------------------------

def height_at_columns(skyline, x0, x1, cols):
    """For each of `cols` equal columns between x0 and x1, the tallest skyline
    height inside that column.

    Taking the max (instead of the height in the middle of the column) makes
    sure a thin tall building doesn't vanish when the picture is scaled down.
    The strips don't overlap, so this loop is O(strips + cols).
    """
    width = (x1 - x0) / cols
    heights = [0] * cols
    for k, (h, x) in enumerate(skyline):
        end = skyline[k + 1][1] if k + 1 < len(skyline) else x1
        if h == 0 or end <= x0:
            continue
        c_start = max(0, int((x - x0) / width))
        c_end = min(cols - 1, int((end - x0) / width - 1e-9))
        for c in range(c_start, c_end + 1):
            heights[c] = max(heights[c], h)
    return heights


def draw_text(skyline, max_cols=72, max_rows=20):
    """Return the skyline as a list of text lines, e.g.

         8 |     ##
         6 | ##########
         4 | ##############
         2 | ###########################
           +-------------------------------
             1   3   5 6     9   11 12  14
    """
    if not skyline:
        return ["(empty skyline - no buildings with height > 0)"]

    x_first, x_last = skyline[0][1], skyline[-1][1]
    max_h = max(h for h, _ in skyline)

    # start the x-axis at 0 when the first building is close to it, so the
    # picture shows where the city actually is
    x0 = 0 if x_first <= (x_last - x_first) / 4 else x_first
    span = x_last - x0

    # how many characters per x unit (zoom in for small cities, scale down for big ones)
    if span <= max_cols:
        per_unit = min(3, max_cols // span)
        cols = span * per_unit
    else:
        per_unit = max_cols / span
        cols = max_cols
    rows = min(max_h, max_rows)
    col_heights = height_at_columns(skyline, x0, x_last, cols)

    lines = []
    label_w = len(str(max_h))
    for r in range(rows, 0, -1):
        level = r * max_h / rows  # height this row stands for
        # label the row with the height, but only on rows where a strip ends,
        # and always the top row
        row_label = ""
        if rows == max_h:
            if any(h == r for h, _ in skyline):
                row_label = str(r)  # a strip has exactly this height
        elif r == rows or r % 5 == 0:
            row_label = str(round(level))  # scaled: label every 5th row
        cells = "".join("#" if col_heights[c] >= level - 1e-9 else " " for c in range(cols))
        lines.append(f"{row_label:>{label_w}} | {cells.rstrip()}")
    lines.append(" " * label_w + " +" + "-" * (cols + 2))

    # x labels under the axis at every point where the height changes;
    # if two labels would touch, the second goes on the next line
    label_lines = [[" "] * (cols + 8) for _ in range(3)]
    skipped = 0
    # with many strips, only the first and last x are labelled
    to_label = skyline if len(skyline) <= 30 else [skyline[0], skyline[-1]]
    if len(to_label) < len(skyline):
        skipped = len(skyline) - 2
    for _, x in to_label:
        pos = int(round((x - x0) * per_unit))
        text = str(x)
        for line in label_lines:
            if all(ch == " " for ch in line[max(0, pos - 1):pos + len(text) + 1]):
                line[pos:pos + len(text)] = list(text)
                break
        else:
            skipped += 1
    for line in label_lines:
        s = "".join(line).rstrip()
        if s:
            lines.append(" " * (label_w + 3) + s)

    lines.append("")
    if per_unit >= 1 and rows == max_h:
        lines.append(f"Scale: 1 row = height 1, {per_unit} character(s) = 1 x unit")
    else:
        lines.append(f"Scaled to fit: 1 row = height {max_h / rows:.3g}, "
                     f"1 character = {1 / per_unit:.3g} x units")
    if skipped:
        lines.append(f"({skipped} x label(s) left out so the labels stay readable)")
    return lines


def draw_svg(buildings, skyline, title=""):
    """Return an SVG image (as a string) of the buildings and their skyline."""
    W, H, M = 900, 460, 55  # image size and margin
    if not skyline:
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="120">'
                f'<rect width="100%" height="100%" fill="white"/>'
                f'<text x="20" y="60" font-family="sans-serif" font-size="16">'
                f'Empty skyline - no buildings with height &gt; 0</text></svg>\n')

    x_first, x_last = skyline[0][1], skyline[-1][1]
    max_h = max(h for h, _ in skyline)
    x0 = 0 if x_first <= (x_last - x_first) / 4 else x_first
    sx = (W - 2 * M) / (x_last - x0)
    sy = (H - 2 * M - 20) / max_h

    def px(x):  # x coordinate -> pixels
        return M + (x - x0) * sx

    def py(h):  # height -> pixels (SVG's y grows downwards)
        return H - M - h * sy

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" font-family="sans-serif">',
           '<rect width="100%" height="100%" fill="white"/>',
           f'<text x="{M}" y="28" font-size="16" font-weight="bold">{title}</text>']

    # buildings (skipped for huge inputs, where they would only make a blur)
    visible = [b for b in buildings if b[0] > 0]
    if len(visible) <= 3000:
        for h, lx, rx in visible:
            out.append(f'<rect x="{px(lx):.2f}" y="{py(h):.2f}" width="{(rx - lx) * sx:.2f}" '
                       f'height="{h * sy:.2f}" fill="#4a7fb5" fill-opacity="0.18" '
                       f'stroke="#4a7fb5" stroke-width="1"/>')

    # axes
    out.append(f'<line x1="{M}" y1="{py(0)}" x2="{W - M + 10}" y2="{py(0)}" stroke="#333"/>')
    out.append(f'<line x1="{M}" y1="{py(0)}" x2="{M}" y2="{M}" stroke="#333"/>')

    # skyline outline: start on the ground, then at every (h, x) go across to x
    # at the old height and up/down to the new height
    points = [(px(skyline[0][1]), py(0))]
    prev_h = 0
    for h, x in skyline:
        points.append((px(x), py(prev_h)))
        points.append((px(x), py(h)))
        prev_h = h
    path = " ".join(f"{a:.2f},{b:.2f}" for a, b in points)
    out.append(f'<polyline points="{path}" fill="none" stroke="#d62728" stroke-width="3" '
               f'stroke-linejoin="miter"/>')

    # labels: x where the height changes, and the heights on the left
    if len(skyline) <= 60:
        last_px = -100
        for k, (h, x) in enumerate(skyline):
            row = 0 if px(x) - last_px > 22 else 1
            if row == 0:
                last_px = px(x)
            out.append(f'<text x="{px(x):.2f}" y="{py(0) + 18 + 14 * row}" font-size="12" '
                       f'text-anchor="middle">{x}</text>')
        for h in sorted({h for h, _ in skyline if h > 0}):
            out.append(f'<text x="{M - 8}" y="{py(h) + 4:.2f}" font-size="12" '
                       f'text-anchor="end">{h}</text>')
            out.append(f'<line x1="{M - 4}" y1="{py(h):.2f}" x2="{M}" y2="{py(h):.2f}" stroke="#333"/>')

    # legend
    out.append(f'<rect x="{W - 250}" y="14" width="14" height="14" fill="#4a7fb5" '
               f'fill-opacity="0.18" stroke="#4a7fb5"/>')
    out.append(f'<text x="{W - 230}" y="26" font-size="12">building</text>')
    out.append(f'<line x1="{W - 160}" y1="21" x2="{W - 135}" y2="21" stroke="#d62728" stroke-width="3"/>')
    out.append(f'<text x="{W - 128}" y="26" font-size="12">skyline</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
