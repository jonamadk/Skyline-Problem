# The Skyline Problem (Divide and Conquer, O(n log n))

CS8045 Advanced Analysis of Algorithms, Fall 2026, Assignment 2

**Team**

Name: Kushal Subedi, Email: ksubedi1@students.kennesaw.edu
Name: Manoj Adhikari, Email: madhikar@students.kennesaw.edu

## Environment

- Python 3.8 or newer (tested on Python 3.13)
- Standard library only, nothing to install

## Files and folders

| Name | What it is |
|------|------------|
| `skyline.py` | The program. Reads the buildings, finds the skyline with divide and conquer in O(n log n) (pseudo-code and running-time analysis are in the comment at the top), and writes the outputs |
| `InputsOutputs/` | Our 4 test inputs, `Input1.txt` to `Input4.txt` |
| `InputsOutputs/TEST-INPUT-INFO.txt` | What each test input checks and where its outputs go |
| `Outputs/` | The outputs, three per input: `InputN_numerical_output.txt`, `InputN_visual_output.svg` and `InputN_textual_output.txt` |
| `SAMPLE_RUNS.txt` | All sample inputs with their outputs in one file |

## How to run the test inputs

Open a terminal in the project folder (the one with `skyline.py`) and run:

```bash
python3 skyline.py InputsOutputs/Input1.txt
python3 skyline.py InputsOutputs/Input2.txt
python3 skyline.py InputsOutputs/Input3.txt
python3 skyline.py InputsOutputs/Input4.txt
```

Alternatively, run all 4 at once (macOS/Linux):

```bash
for i in 1 2 3 4; do
    python3 skyline.py InputsOutputs/Input$i.txt
done
```

On Windows, use `python` instead of `python3` and `InputsOutputs\Input1.txt`.

Each run writes three files to `Outputs/`, named after the input file:

| File | What's in it |
|------|--------------|
| `Outputs/Input1_numerical_output.txt` | The skyline as `h, x` lines, the format the assignment asks for |
| `Outputs/Input1_visual_output.svg` | A picture: every building as a light blue box and the skyline as a red outline (open in any web browser) |
| `Outputs/Input1_textual_output.txt` | The skyline drawn with `#` characters (also printed on screen) |

**Absolute paths.** The assignment gives the program the paths to the input and output
files. That works too:

```bash
python3 skyline.py /full/path/to/HW2_Skyline-Algo/InputsOutputs/Input1.txt /full/path/to/HW2_Skyline-Algo/Outputs/Input1_numerical_output.txt
```

The numerical output is written to exactly the path given. The visual and textual outputs
go in the same folder. Put a path in quotes if it contains spaces.

| Input | What it tests |
|-------|---------------|
| Input1 | The example from the assignment sheet (output matches the sheet exactly) |
| Input2 | Ties and overlaps: touching buildings with the same height become one strip, a duplicate building, buildings sharing an x, a building hidden behind taller ones, a wide low building under everything |
| Input3 | Gaps and ground level: a building at x = 0, a height-0 building, gaps where the skyline drops to 0, touching buildings of different heights |
| Input4 | Unsorted input with messy formatting (blank lines, extra spaces, brackets); nested buildings forming a staircase up and down, then a separate group |

## Create and run your own input

1. Create a text file, for example `InputsOutputs/Input5.txt`.
2. Write one building per line: `H, Lx, Rx` (height, left x, right x). Buildings can be in
   any order.

```text
6, 1, 6
8, 3, 5
4, 4, 9
2, 7, 12
7, 11, 14
```

3. Run it:

```bash
python3 skyline.py InputsOutputs/Input5.txt
```

The results go to `Outputs/Input5_numerical_output.txt`, `Outputs/Input5_visual_output.svg`
and `Outputs/Input5_textual_output.txt`. Any file name works: `my_city.txt` gives
`Outputs/my_city_numerical_output.txt` and so on.

Notes:
- All values are non-negative whole numbers and `Lx < Rx`. `Lx = 0` is allowed.
  A building with height 0 doesn't appear in the skyline.
- Blank lines, extra spaces and brackets such as `(6, 1, 6)` are fine.
- A bad line stops the program with an error that gives the line number. Examples: a
  wrong number of values, a non-number, a negative value, or `Lx >= Rx`. The error is
  also written to the numerical output file, so every run leaves a record.
- An input with no buildings (or only height-0 buildings) gives an empty numerical output.

## Output

**Numerical output** (`InputN_numerical_output.txt`): one strip per line, `h, x`, which is
the height of the strip and the x where it starts. A point is listed only where the height
changes, and the last line is always `0, x`, where the skyline goes back down to the
ground. For the example above:

```text
6, 1
8, 3
6, 5
4, 6
2, 9
7, 11
0, 14
```

**Textual output** (`InputN_textual_output.txt`): the same skyline drawn with `#`:

```text
8 |          ######
7 |          ######                  #########
6 |    ###############               #########
  |    ###############               #########
4 |    ########################      #########
  |    ########################      #########
2 |    #######################################
  |    #######################################
  +--------------------------------------------
       1     3     5  6        9     11       14
```

**Visual output** (`InputN_visual_output.svg`): open it in any web browser to see each
building as a light blue box and the skyline as a thick red outline on top.

Large inputs are scaled down to fit in the pictures. The pictures are drawn after the
skyline is found, so they are not part of the O(n log n) algorithm. They only use the
Python standard library.
