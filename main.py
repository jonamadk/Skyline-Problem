# CS8045 - Advanced Analysis of Algorithms, Fall 2026 - Assignment 2
# The Skyline Problem, solved with divide and conquer in O(n log n).
#
# The program is split into two files:
#   main.py       - this file: reads the input, finds the skyline (the algorithm)
#                   and writes the outputs. This is the file you run.
#   visualize.py  - draws the two pictures of the skyline (textual and visual
#                   output). Not part of the algorithm; main.py calls it at the end.

#----------------------------------------------------------------------------
#                           Team and Authorship
#----------------------------------------------------------------------------
#   Name: Kushal Subedi, Email: ksubedi1@students.kennesaw.edu
#   Name: Manoj Adhikari, Email: madhikar@students.kennesaw.edu
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
#                      Instructions to run the program
# ---------------------------------------------------------------------------
# Run:  python3 main.py <input_file> [output_file]
#   e.g. python3 main.py InputsOutputs/Input1.txt
#   or   python3 main.py /Users/me/HW2_Skyline-Algo/InputsOutputs/Input1.txt /Users/me/HW2_Skyline-Algo/Outputs/Output1.txt
#
# Paths can be absolute (as the assignment asks) or relative. Each run writes
# three files, named after the input, in the Outputs folder next to this script
# (the two pictures are drawn by visualize.py):
#   Outputs/Output1.txt          - the skyline as "h, x" lines
#   Outputs/visual_output1.svg   - a picture of it (open in a web browser)
#   Outputs/textual_output1.txt  - the skyline drawn with '#' characters
#----------------------------------------------------------------------------

#----------------------------------------------------------------------------
# Input file:       one building per line, "H, Lx, Rx" (height, left x, right x)
# Numerical output: one strip per line,    "h, x"      (height of the strip, x where it starts)
#                   the last line is always "0, x" = where the skyline drops back to the ground

#----------------------------------------------------------------------------



# ---------------------------------------------------------------------------
#                             Pseudo-code
# ---------------------------------------------------------------------------
#
#   SKYLINE(B[lo..hi])                      # B = list of buildings (H, Lx, Rx)
#       if B is empty:
#           return []
#       if B has one building (H, L, R):
#           return [(H, L), (0, R)]         # go up to H at L, back down to 0 at R
#       mid = (lo + hi) / 2
#       left  = SKYLINE(B[lo..mid])
#       right = SKYLINE(B[mid+1..hi])
#       return MERGE(left, right)
#
#   MERGE(left, right)                      # both are lists of (h, x) sorted by x
#       i = j = 0
#       h1 = h2 = 0                         # current height of the left / right skyline
#       result = []
#       while i < len(left) and j < len(right):
#           if left[i].x < right[j].x:
#               x = left[i].x;  h1 = left[i].h;  i++
#           else if right[j].x < left[i].x:
#               x = right[j].x; h2 = right[j].h; j++
#           else:                           # both change at the same x
#               x = left[i].x;  h1 = left[i].h;  h2 = right[j].h;  i++; j++
#           APPEND(result, max(h1, h2), x)
#       # one side is finished, so its height is 0 from here on and the
#       # rest of the other side can be copied as it is
#       for each remaining (h, x) in left or right:
#           APPEND(result, h, x)
#       return result
#
#   APPEND(result, h, x)
#       last_h = height of the last strip in result (0 if result is empty)
#       if h != last_h:                     # only record a point where the height changes
#           result.append((h, x))
#
# Running time:
#   MERGE walks through both lists once, so it is O(size of left + size of right) = O(n).
#   Each level of recursion halves the list, so there are log n levels, each doing
#   O(n) merging work in total:  T(n) = 2T(n/2) + O(n)  =>  T(n) = O(n log n)
#   (same recurrence as merge sort). Extra memory is O(n).
# ---------------------------------------------------------------------------

import os
import sys

# drawing functions for the textual and visual outputs (see visualize.py)
from visualize import draw_text, draw_svg


def error(msg):
    """Print an error message and stop the program."""
    print(f"Error: {msg}", file=sys.stderr)
    sys.exit(1)


def read_buildings(input_path):
    """Read the input file and return a list of buildings as (H, Lx, Rx) tuples.

    Each non-empty line must have three comma-separated non-negative integers.
    Brackets are ignored, so "(6, 1, 6)" works as well as "6, 1, 6".
    Any line that doesn't make sense raises a ValueError with the line number,
    so a typo in the input doesn't silently give a wrong skyline.
    """
    buildings = []
    with open(input_path, "r", encoding="utf-8-sig") as file:
        for line_no, line in enumerate(file, start=1):
            line = line.strip().strip("()[]")
            if not line:
                continue  # skip blank lines

            parts = [p.strip() for p in line.split(",") if p.strip()]
            if len(parts) != 3:
                raise ValueError(f"line {line_no}: expected 'H, Lx, Rx' but got '{line}'")
            try:
                h, lx, rx = (int(p) for p in parts)
            except ValueError:
                raise ValueError(f"line {line_no}: values must be whole numbers, got '{line}'") from None

            if h < 0 or lx < 0 or rx < 0:
                raise ValueError(f"line {line_no}: values can't be negative ('{line}')")
            if lx >= rx:
                raise ValueError(f"line {line_no}: left x must be smaller than right x ('{line}')")

            buildings.append((h, lx, rx))
    return buildings


def append_strip(result, h, x):
    """Add the point (h, x) to a skyline, but only if the height actually changes.

    This is what keeps the output clean: two touching buildings with the same
    height become one strip, and a building completely hidden behind a taller
    one adds nothing.
    """
    last_h = result[-1][0] if result else 0  # before the first strip we're on the ground
    if h != last_h:
        result.append((h, x))


def merge_skylines(left, right):
    """Merge two skylines into one. Both are lists of (h, x) sorted by x.

    We sweep from left to right over the x values of both lists (like the merge
    step of merge sort). h1 and h2 remember how tall the left and the right
    skyline are at the current x; the merged skyline is the taller of the two.
    Runs in O(len(left) + len(right)).
    """
    i = j = 0
    h1 = h2 = 0
    result = []

    while i < len(left) and j < len(right):
        x1 = left[i][1]
        x2 = right[j][1]

        if x1 < x2:
            # only the left skyline changes here
            h1 = left[i][0]
            x = x1
            i += 1
        elif x2 < x1:
            # only the right skyline changes here
            h2 = right[j][0]
            x = x2
            j += 1
        else:
            # both change at the same x, take both changes before comparing,
            # otherwise we'd output two points with the same x
            h1 = left[i][0]
            h2 = right[j][0]
            x = x1
            i += 1
            j += 1

        append_strip(result, max(h1, h2), x)

    # One list is used up. Its last point is always a drop to height 0, so the
    # other list's remaining points can be copied over unchanged.
    for h, x in left[i:]:
        append_strip(result, h, x)
    for h, x in right[j:]:
        append_strip(result, h, x)

    return result


def find_skyline(buildings, lo, hi):
    """Divide and conquer: skyline of buildings[lo:hi]."""
    count = hi - lo
    if count == 0:
        return []
    if count == 1:
        h, lx, rx = buildings[lo]
        if h == 0:
            return []  # a building with height 0 doesn't show up in the skyline
        return [(h, lx), (0, rx)]

    mid = (lo + hi) // 2
    left = find_skyline(buildings, lo, mid)    # skyline of the first half
    right = find_skyline(buildings, mid, hi)   # skyline of the second half
    return merge_skylines(left, right)


def output_paths(input_path, numerical_path=None):
    """The three output files for one input, all in the Outputs folder next to
    this script, numbered like the input:

        Input1.txt -> Outputs/Output1.txt            the skyline as "h, x" lines
                      Outputs/visual_output1.svg     picture (open in a web browser)
                      Outputs/textual_output1.txt    the skyline drawn with '#'

    Any other input name uses the name instead of the number:
        my_city.txt -> Outputs/my_city_output.txt, my_city_visual_output.svg,
                       my_city_textual_output.txt

    If an output file is given on the command line, the "h, x" lines are
    written exactly there, and the other two go in the same folder.
    """
    base = os.path.splitext(os.path.basename(input_path))[0]
    if base.lower().startswith("input") and base[5:].isdigit():
        n = base[5:]
        names = (f"Output{n}.txt", f"visual_output{n}.svg", f"textual_output{n}.txt")
    else:
        names = (f"{base}_output.txt", f"{base}_visual_output.svg", f"{base}_textual_output.txt")

    if numerical_path is None:
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Outputs")
        numerical_path = os.path.join(folder, names[0])
    else:
        folder = os.path.dirname(numerical_path)
    return folder, numerical_path, os.path.join(folder, names[1]), os.path.join(folder, names[2])


def main():
    script = os.path.basename(sys.argv[0])
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print(
            "Error: please give the input file (and optionally the output file).\n"
            "\n"
            "Usage:\n"
            f"    python3 {script} <input_file> [output_file]\n"
            "\n"
            "Example, from inside the project folder:\n"
            f"    python3 {script} InputsOutputs/Input1.txt\n"
            "    (writes Outputs/Output1.txt, Outputs/visual_output1.svg\n"
            "     and Outputs/textual_output1.txt)\n"
            "\n"
            "(The Run button in an editor starts the script without an input file,\n"
            " which is why you see this message.)",
            file=sys.stderr,
        )
        sys.exit(1)

    # Relative paths (and paths starting with ~) are turned into full paths, so the messages below
    # always show exactly which files were used
    input_path = os.path.abspath(os.path.expanduser(sys.argv[1]))
    given = os.path.abspath(os.path.expanduser(sys.argv[2])) if len(sys.argv) == 3 else None
    folder, numerical_path, visual_path, textual_path = output_paths(input_path, given)

    if not os.path.isfile(input_path):
        error(f"input file '{input_path}' does not exist.\n"
              f"Make sure the path is right, e.g. python3 {script} InputsOutputs/Input1.txt")
    if given is None:
        os.makedirs(folder, exist_ok=True)  # create Outputs/ the first time
    elif not os.path.isdir(folder):
        error(f"the folder for the output file '{given}' does not exist")

    try:
        buildings = read_buildings(input_path)
    except ValueError as err:
        # still write the numerical output file, so every run leaves a record
        with open(numerical_path, "w") as out_file:
            out_file.write(f"Error: {err}\n")
        error(f"{err}\n(the error was also written to {numerical_path})")

    skyline = find_skyline(buildings, 0, len(buildings))

    # 1. numerical output: "h, x" lines, exactly the format the assignment asks for
    lines = [f"{h}, {x}" for h, x in skyline]
    with open(numerical_path, "w") as out_file:
        out_file.write("\n".join(lines) + ("\n" if lines else ""))

    # 2. textual output: the skyline drawn with '#' characters
    picture = draw_text(skyline)
    with open(textual_path, "w") as f:
        f.write(f"Skyline of {os.path.basename(input_path)}\n\n" + "\n".join(picture) + "\n")

    # 3. visual output: SVG image (skipped only for enormous skylines)
    if len(skyline) <= 20000:
        with open(visual_path, "w") as f:
            f.write(draw_svg(buildings, skyline, f"Skyline of {os.path.basename(input_path)}"))
        visual_note = f"{visual_path}  (open in a web browser)"
    else:
        visual_note = "skipped (too many strips to draw)"

    # screen: what was read, the skyline, the picture, and where everything went
    print(f"Input:  {input_path}  ({len(buildings)} building(s))")
    if lines:
        print(f"Skyline ({len(lines)} strips, h, x):")
        if len(lines) <= 50:
            print("\n".join(lines))
        else:
            print("\n".join(lines[:25]))
            print(f"... ({len(lines) - 25} more lines in the numerical output file)")
    else:
        print("No buildings with height > 0, so the skyline is empty.")
    print()
    print("\n".join(picture))
    print()
    print(f"Numerical output: {numerical_path}")
    print(f"Textual output:   {textual_path}")
    print(f"Visual output:    {visual_note}")


if __name__ == "__main__":
    main()
