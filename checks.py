"""Consistency checks between Table_1.csv (the supplementary spreadsheet) and the paper's own
tables and text. NumPy only; no generator is needed except for check 7.

1. Table 1 mean (SD) of the numeric rows vs the spreadsheet's own mean (SD).
2. Age: the printed range and the 43 cells equal to 65.
3. The numeric columns against the scales the paper gives for them.
4. Number of decimal digits.
5. The numeric columns are independent of one another.
6. Categorical columns vs the counts printed in Tables 1 and 2.
7. Stream search for the categorical columns (seed 0, NumPy legacy generator).
8. Variables the paper analyses that the spreadsheet does not contain.

Run:  python checks.py      (about 30 seconds)
"""
import csv
import itertools
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "Table_1.csv", encoding="utf-8")))
cols = list(rows[0])
N = len(rows)


def num(name):
    return np.array([float(r[name]) for r in rows])


def cat(name):
    return [r[name] for r in rows]


NUMERIC = ["Age", "BMI", "Functional Mobility", "Pain Level", "Mental Health Status",
           "Chronic Pain Duration", "Physiotherapy Satisfaction"]
# Table 1, Total column, "Mean (SD)"
TABLE1 = {"Age": (72.5, 6.3), "BMI": (27.8, 4.2), "Functional Mobility": (3.2, 1.1),
          "Pain Level": (4.5, 2.3), "Mental Health Status": (3.8, 1.2),
          "Chronic Pain Duration": (5.4, 3.2), "Physiotherapy Satisfaction": (4.1, 1.0)}
# scales printed in Table 1's row labels
SCALE = {"Functional Mobility": (1, 5), "Pain Level": (0, 10), "Mental Health Status": (1, 5),
         "Physiotherapy Satisfaction": (1, 5), "Chronic Pain Duration": (0, None), "BMI": (0, None)}

print("1. Table 1 mean (SD) vs the spreadsheet's mean (SD), n = 384")
for c in NUMERIC:
    x = num(c)
    m, s = TABLE1[c]
    z = (x.mean() - m) / (x.std(ddof=1) / np.sqrt(N))
    print(f"   {c:28s} Table 1 {m:5.1f} ({s:3.1f})   spreadsheet {x.mean():6.2f} ({x.std(ddof=1):4.2f})"
          f"   mean differs by {x.mean() - m:+.2f} ({z:+.1f} standard errors)")

print("\n2. Age")
age = num("Age")
print(f"   Table 1 prints range 65-90; the spreadsheet runs {age.min():g} to {age.max():.2f}.")
print(f"   {int((age == 65).sum())} cells equal exactly 65 and none is below 65; the largest is {age.max():.2f}, "
      f"so no cell lies in 87.52-90.")
print(f"   Table 1 prints SD 6.3 for age; the spreadsheet's SD is {age.std(ddof=1):.2f}.")

print("\n3. Numeric columns vs the scales in Table 1's row labels")
for c, (lo, hi) in SCALE.items():
    x = num(c)
    below = int((x < lo).sum())
    above = int((x > hi).sum()) if hi is not None else 0
    rng = f"{lo}-{hi}" if hi is not None else f">= {lo}"
    print(f"   {c:28s} scale {rng:5s}  below: {below:3d}  above: {above:3d}  "
          f"min {x.min():7.3f}  max {x.max():7.3f}")
SCORES = ["Functional Mobility", "Pain Level", "Mental Health Status", "Physiotherapy Satisfaction"]
print(f"   Whole-number values in the 4 score columns: "
      f"{sum(int(float(r[c]).is_integer()) for r in rows for c in SCORES)} of {N * len(SCORES)} cells.")

print("\n4. Digits per value (significant digits in the stored text)")
for c in NUMERIC:
    digits = [len(r[c].replace("-", "").replace(".", "").lstrip("0")) for r in rows
              if not (c == "Age" and r[c] == "65.0")]
    print(f"   {c:28s} median {int(np.median(digits))} digits, minimum {min(digits)}"
          + (" (Age: the cells equal to 65 left out)" if c == "Age" else ""))

print("\n5. Correlations between the 7 numeric columns (21 pairs, n = 384)")
X = np.array([num(c) for c in NUMERIC])
R = np.corrcoef(X)
pairs = [(abs(R[i, j]), NUMERIC[i], NUMERIC[j], R[i, j]) for i, j in itertools.combinations(range(7), 2)]
pairs.sort(reverse=True)
print(f"   largest |r| = {pairs[0][0]:.3f} ({pairs[0][1]} / {pairs[0][2]}); "
      f"{sum(p[0] < 0.10 for p in pairs)} of 21 pairs have |r| < 0.10.")
print("   For independent columns of 384 values, |r| > 0.10 is expected for about 5% of pairs.")

print("\n6. Categorical columns vs the counts printed in the tables")
T1 = {  # Table 1, Total column, in the paper's order
    "Living Situation": {"Alone": 154, "With Family": 176, "In a Care Facility": 54},
    "Marital Status": {"Married": 212, "Widowed": 110, "Single/Never Married": 32, "Divorced/Separated": 30},
    "Education Level": {"No Formal Education": 48, "Primary School": 110, "Secondary School": 142,
                        "Higher Education": 84},
    "Smoking Status": {"Current Smoker": 48, "Former Smoker": 116, "Never Smoked": 220},
    "Exercise Frequency": {"None": 134, "1-2 times": 116, "3-4 times": 86, "5 or more times": 48},
    "Primary Chronic Disease": {"Arthritis": 150, "Osteoporosis": 112, "COPD": 78, "Diabetes": 92,
                                "Hypertension": 176},
}
for c, want in T1.items():
    have = Counter(cat(c))
    same = all(have[k] == v for k, v in want.items()) and sum(have.values()) == N
    print(f"   {c:26s} spreadsheet {dict(have)}  Table 1 {want}  {'IDENTICAL' if same else 'differ'}")
print(f"   (Table 1's disease counts sum to {sum(T1['Primary Chronic Disease'].values())}, a person can have "
      f"several; the spreadsheet column has one value per row, summing to {N}.)")
T2 = {  # Table 2: Daily, Weekly, Monthly, Less than monthly, As needed
    "Strength Training": [36, 87, 70, 88, 88], "Balance and Coordination Exercises": [12, 58, 65, 39, 87],
    "Flexibility Exercises": [46, 88, 81, 37, 25], "Aerobic Conditioning": [77, 72, 9, 20, 80],
    "Pain Management Techniques": [69, 79, 47, 64, 82], "Other": [99, 88, 49, 29, 19]}
LEVELS = ["Daily", "Weekly", "Monthly", "Less than Monthly", "As Needed"]
print("   Table 2 (Daily, Weekly, Monthly, Less than monthly, As needed) vs the spreadsheet:")
for c, want in T2.items():
    have = Counter(cat(c))
    got = [have[k] for k in LEVELS]
    print(f"   {c:36s} Table 2 {want} (sum {sum(want)})  spreadsheet {got} (sum {sum(got)})  "
          f"{'IDENTICAL' if got == want else 'differ'}")

print("\n7. Stream search for the categorical columns (NumPy legacy generator, mostly seed 0)")
rs = np.random.RandomState(0)
W = 30000
words = rs.randint(0, 2 ** 32, size=W + 1000, dtype=np.uint32).astype(np.uint64)
dbl = lambda s, n: ((words[s:s + 2 * n:2] >> np.uint64(5)) * np.uint64(67108864)
                    + (words[s + 1:s + 2 * n:2] >> np.uint64(6))) / 9007199254740992.0
CAT = cols[7:]
print("   (a) np.random.choice(categories, 384, p=...): the 384 doubles u at ANY word offset 0-%d must sort the" % W)
print("       rows into one run per category. Fewest category changes found when the rows are sorted by u")
print("       (a match needs categories-1):")
for c in CAT:
    names = sorted(set(cat(c)))
    codes = np.array([names.index(v) for v in cat(c)])
    best = min((int((np.diff(codes[np.argsort(dbl(s, N))]) != 0).sum()), s) for s in range(W))
    print(f"       {c:36s} {len(names)} categories, need {len(names) - 1}, best {best[0]} (offset {best[1]})")
print("   (b) np.random.choice(categories, 384) / randint, masked 32-bit words: longest prefix of the column")
print("       that a single category-to-value map explains, over every start in the stream:")
for c in CAT:
    names = sorted(set(cat(c)))
    k = len(names)
    codes = np.array([names.index(v) for v in cat(c)])
    mask = np.uint64((1 << (k - 1).bit_length()) - 1)
    v = words[:W] & mask
    acc = v[v <= k - 1]
    best = 0
    for s in range(len(acc) - N):
        mp = {}
        n_ok = 0
        for a, b in zip(codes, acc[s:s + N]):
            if mp.setdefault(a, b) != b or (b in mp.values() and list(mp.values()).count(b) > 1):
                break
            n_ok += 1
        best = max(best, n_ok)
    print(f"       {c:36s} longest consistent prefix {best} of {N} rows")
print("   (c) np.random.shuffle of a list built from the printed counts (Living Situation, Marital Status),")
print("       every start offset 0-8000: fewest category runs in the un-shuffled order (a match needs categories-1):")


def unshuffled_runs(codes, s):
    P = list(range(N))
    p = s
    for i in range(N - 1, 0, -1):
        m = (1 << i.bit_length()) - 1
        while True:
            j = int(words[p]) & m
            p += 1
            if j <= i:
                break
        P[i], P[j] = P[j], P[i]
    base = np.empty(N, int)
    base[P] = codes
    return int((np.diff(base) != 0).sum())


for c in ("Living Situation", "Marital Status"):
    names = sorted(set(cat(c)))
    codes = np.array([names.index(v) for v in cat(c)])
    best = min((unshuffled_runs(codes, s), s) for s in range(0, 8000, 1))
    print(f"       {c:36s} need {len(names) - 1}, best {best[0]} (offset {best[1]})")
print("   (d) np.random.seed(k); np.random.choice(..., p=...) for Living Situation, k = 0-19999 (first 384 doubles):")
names = sorted(set(cat("Living Situation")))
codes = np.array([names.index(v) for v in cat("Living Situation")])
best = min((int((np.diff(codes[np.argsort(np.random.RandomState(k).random_sample(N))]) != 0).sum()), k)
           for k in range(20000))
print(f"       need 2 category changes, best {best[0]} (seed {best[1]})")
print("   No categorical column was reproduced by any of these four recipes.")

print("\n8. Variables the paper analyses that the spreadsheet does not contain")
print("   Spreadsheet columns:", ", ".join(cols))
for v in ("sex / gender (Table 1 men and women)", "falls in the past year", "physiotherapy in the past year",
          "session frequency and duration (Table 3, Figure 1, regression)",
          "pain and mobility improvement, functional independence, quality of life"):
    print("   absent:", v)
