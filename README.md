# Mini NPU Simulator

A terminal program that decides whether a 3×3 grid of 0s and 1s is an X or a + shape, using MAC (multiply–accumulate) operations. You can type a grid in and save it to `data.json`, or analyze every grid in `data.json` at once and write the results to `result.json`.

Written in Python with only the standard library, for Mission 3 (Week 3).

## How to run

You need Python 3.10 or higher. There is nothing to install.

```bash
git clone https://github.com/chuck1z/week3-npu-simulator.git
cd week3-npu-simulator
python3 npu_sim.py
```

Run it from the project folder, since `data.json` and `result.json` are read and written in the current folder.

| Menu | What it does |
|---|---|
| 1. User input (3x3) | Asks for 3 rows, prints the MAC scores and the result, and can save the grid to `data.json`. |
| 2. Analyze data.json | Classifies every grid in `data.json`, prints the results and saves them to `result.json`. |
| 0. Exit | Quits the program. |

A row with the wrong number of values, or a value other than 0 or 1, shows the reason and asks for that row again. Any other menu choice shows `Please choose 0, 1, or 2.` Ctrl+C or Ctrl+D exits without an error.

## How it works

Each grid is compared with two templates:

```
X template    + template
1 0 1         0 1 0
0 1 0         1 1 1
1 0 1         0 1 0
```

`mac_score` multiplies the values at the same position in the grid and the template and adds them up, using two nested loops (9 MAC operations per template). The template with the higher score wins. If both scores are equal, the result is `UNKNOWN`. In Mode 2, a grid that is not 3×3, or holds anything other than 0 and 1, is recorded as `INVALID` and the rest are still analyzed.

## Sample run

```
=== Mini NPU Simulator ===

[Select Mode]
1. User input (3x3)
2. Analyze data.json
0. Exit
Select: 1

Enter the 3x3 array, 3 values per row (0 or 1, separated by spaces)
Row 1: 1 0 1
Row 2: 0 1
 Invalid input: Enter exactly 3 numbers. Please try again.
Row 2: 0 1 0
Row 3: 1 0 1

[MAC score] X=5, +=1
[Result] X
Save to data.json? (y/n): y
Name to save (id): my_x
Saved to data.json. (1 total)
```

Mode 2 with the 6 example grids:

```
Select: 2

[Analyze data.json] 6 arrays
p1: X (X=5, +=1)
p2: + (X=1, +=5)
p3: X (X=4, +=1)
p4: + (X=2, +=5)
p5: UNKNOWN (X=5, +=5)
p6: INVALID (Not a 3x3 array)
Results saved to result.json.
```

## Why all 1s gives UNKNOWN

When all 9 cells are 1, the grid covers every filled cell of both templates. Each template has exactly 5 filled cells, so both scores are 5 and neither wins. MAC only adds points where the grid and the template are both 1, and never takes points away for extra cells, so it has no way to tell a full grid apart from either shape.

## Files

```
week3-npu-simulator/
├── npu_sim.py     # the whole program: input, MAC, JSON, menu
├── data.json      # saved grids (the 6 examples plus grids saved from Mode 1)
├── result.json    # output of Mode 2
└── README.md
```
