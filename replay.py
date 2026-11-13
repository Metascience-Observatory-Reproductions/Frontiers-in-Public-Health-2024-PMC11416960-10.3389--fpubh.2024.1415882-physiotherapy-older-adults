"""Regenerate the seven numeric columns of Table_1.XLSX (the supplementary file of the paper) with
NumPy's legacy generator and compare every cell with the published value. NumPy only.

The recipe is one program: seed once, then draw the columns in spreadsheet order, 384 values each,
from a normal distribution whose mean and SD are the values printed in the paper's Table 1 (Total
column). Age is held at 65 where the draw falls below 65.

A cell counts as reproduced when the generated value, rounded to 16 significant digits, equals the
published value. Writes compare.csv (published, generated, diff = published - generated) and exits
non-zero unless every numeric cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 384
# column, mean, SD: the "Mean (SD)" of the Total column of the paper's Table 1
RECIPE = [
    ("Age", 72.5, 6.3),
    ("BMI", 27.8, 4.2),
    ("Functional Mobility", 3.2, 1.1),
    ("Pain Level", 4.5, 2.3),
    ("Mental Health Status", 3.8, 1.2),
    ("Chronic Pain Duration", 5.4, 3.2),
    ("Physiotherapy Satisfaction", 4.1, 1.0),
]
AGE_FLOOR = 65.0

rows = list(csv.DictReader(open(HERE / "Table_1.csv", encoding="utf-8")))
assert len(rows) == N

np.random.seed(0)
generated, clipped = {}, {}
for name, mean, sd in RECIPE:
    draw = np.random.normal(mean, sd, N)
    if name == "Age":
        clipped[name] = draw < AGE_FLOOR
        draw = np.maximum(draw, AGE_FLOOR)
    generated[name] = draw

header = ["row"]
for name, _, _ in RECIPE:
    header += [f"{name}_published", f"{name}_generated", f"{name}_diff"]
out = [dict(row=i + 2) for i in range(N)]      # row = spreadsheet row (the header is row 1)
ok_total = n_total = 0
for name, _, _ in RECIPE:
    ok = 0
    for i in range(N):
        pub = float(rows[i][name])
        gen = float(generated[name][i])
        same = float(f"{gen:.16g}") == pub
        ok += same
        d = pub - gen
        out[i].update({f"{name}_published": rows[i][name], f"{name}_generated": repr(gen),
                       f"{name}_diff": "0" if d == 0 else f"{d:.2e}"})
    extra = (f" ({int(clipped[name].sum())} of them held at {AGE_FLOOR:g} where the draw was below it)"
             if name in clipped else "")
    print(f"{name}: {ok} of {N} cells reproduced{extra}")
    ok_total += ok
    n_total += N

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, header)
    w.writeheader()
    w.writerows(out)

n_clip = int(clipped["Age"].sum())
print(f"\n{ok_total} of {n_total} numeric cells reproduced "
      f"({n_total - n_clip} equal a draw, {n_clip} Age cells equal the lower bound {AGE_FLOOR:g}).")
sys.exit(0 if ok_total == n_total else 1)
