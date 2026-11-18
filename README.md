# Reproducing data in "Exploring the impact of physiotherapy on health outcomes in older adults with chronic diseases: a cross-sectional analysis" with a random number generator

**Summary**

- All **2,688 numeric cells** of the paper's supplementary spreadsheet `Table_1.XLSX` (seven columns x 384 rows) are reproduced by NumPy's legacy generator seeded with 0: 2,645 cells equal a draw, and 43 Age cells equal 65 where the draw fell below 65.
- The recipe is one program: `np.random.seed(0)`, then `np.random.normal(mean, sd, 384)` for each column in spreadsheet order. The means and SDs are the values printed in the paper's Table 1 (for example Age 72.5 (6.3), BMI 27.8 (4.2)).
- The paper presents the 384 participants as recruited older adults whose data were collected by questionnaire and interview. It does not say anywhere that any values were simulated or generated.
- Scores the paper defines on 1-5 and 0-10 scales appear in the spreadsheet as unrounded decimals, many outside those scales (for example 10 negative pain scores and 59 satisfaction scores above 5).
- Twelve categorical columns are **not** reproduced by any recipe tried. Five of them have counts identical to the counts printed in Table 1.

## Paper

Reddy R. S., Alahmari K. A., Alshahrani M. S., et al. (13 authors). "Exploring the impact of
physiotherapy on health outcomes in older adults with chronic diseases: a cross-sectional
analysis." *Frontiers in Public Health* 2024; 12: 1415882, published 9 September 2024.
[doi:10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11416960).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The article lists `Table_1.XLSX` as its only supplementary file and does not describe it. The
Data availability statement says "The datasets presented in this study can be found in online
repositories", followed by "Zenodo: DOI: 10.5281/zenodo.10781036". The spreadsheet (`Sheet1`,
384 rows, 19 columns) has one row per participant: seven numeric columns (Age, BMI, Functional
Mobility, Pain Level, Mental Health Status, Chronic Pain Duration, Physiotherapy Satisfaction) and
twelve categorical ones (living situation, marital status, education, primary chronic disease,
smoking, exercise frequency, six physiotherapy types). `Table_1.csv` is the sheet,
transcribed.

What the paper says the participants are. The Methods (in the abstract) say "In a
cross-sectional design, 384 older adults with chronic conditions such as arthritis, osteoporosis,
Chronic Obstructive Pulmonary Disease (COPD), diabetes, and hypertension were recruited." The
Sampling strategy section says "A stratified random sampling technique was employed, categorizing
the population into different strata based on age, gender, and type of chronic disease." The Data
collection procedures section says "Data were collected through structured interviews and
questionnaires." Table 1 is captioned "Demographic and baseline characteristics of participants (N
= 384)." The words simulated, synthetic, hypothetical and seed do not occur in the article.

## Finding

```python
import numpy as np

np.random.seed(0)
for column, mean, sd in [("Age", 72.5, 6.3), ("BMI", 27.8, 4.2), ("Functional Mobility", 3.2, 1.1),
                         ("Pain Level", 4.5, 2.3), ("Mental Health Status", 3.8, 1.2),
                         ("Chronic Pain Duration", 5.4, 3.2), ("Physiotherapy Satisfaction", 4.1, 1.0)]:
    values = np.random.normal(mean, sd, 384)      # one column, rows 2-385 of the sheet
    if column == "Age":
        values = np.maximum(values, 65)           # 43 draws fall below 65
```

- **The columns are consecutive blocks of one stream.** Age takes draws 0-383, BMI 384-767, and so
  on to Physiotherapy Satisfaction 2,304-2,687, with no gap and no overlap.
- **Parameters.** Each mean and SD is the "Mean (SD)" printed in the Total column of the paper's
  Table 1. They are not the spreadsheet's own statistics: the spreadsheet's BMI mean is 27.35, not
  27.8, and its Age SD is 5.68, not 6.3 (supporting observations 1-2).
- **Age floor.** 43 Age cells equal exactly 65. In each of these 43 rows the unclipped draw is
  below 65 (the lowest is 55.03), and in the other 341 rows the cell equals the draw. No Age cell
  is above 87.51, although Table 1 prints a range of 65-90.
- **Precision.** The cells carry about 16 significant digits. A cell counts as reproduced when the
  generated value rounded to 16 significant digits equals it; `compare.csv` shows the exact
  differences (at most about 7e-15).
- **Derived columns.** None.
- **The paper does not say the values were simulated or generated.**

Run `python replay.py` (NumPy only). It writes `compare.csv`, exits non-zero on any mismatch and
prints:

    Age: 384 of 384 cells reproduced (43 of them held at 65 where the draw was below it)
    ...
    2688 of 2688 numeric cells reproduced (2645 equal a draw, 43 Age cells equal the lower bound 65).

## Published vs generated values

First rows, row 22 (an Age cell held at 65: its draw is 56.416164) and last rows of each column,
rounded for display. `compare.csv` has all 2,688 pairs with exact values.

<table>
<tr><th rowspan="2">Sheet row</th><th colspan="2">Age</th><th colspan="2">BMI</th><th colspan="2">Functional Mobility</th><th colspan="2">Pain Level</th><th colspan="2">Mental Health Status</th><th colspan="2">Chronic Pain Duration</th><th colspan="2">Physiotherapy Satisfaction</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>83.61353</td><td>83.61353</td><td>27.962248</td><td>27.962248</td><td>5.23455</td><td>5.23455</td><td>4.975388</td><td>4.975388</td><td>1.856768</td><td>1.856768</td><td>9.849709</td><td>9.849709</td><td>4.561469</td><td>4.561469</td></tr>
<tr><td>3</td><td>75.02099</td><td>75.02099</td><td>20.841797</td><td>20.841797</td><td>2.964417</td><td>2.964417</td><td>5.721398</td><td>5.721398</td><td>3.186751</td><td>3.186751</td><td>0.147684</td><td>0.147684</td><td>4.053519</td><td>4.053519</td></tr>
<tr><td>4</td><td>78.666049</td><td>78.666049</td><td>23.660855</td><td>23.660855</td><td>2.651082</td><td>2.651082</td><td>5.050035</td><td>5.050035</td><td>5.888755</td><td>5.888755</td><td>4.903885</td><td>4.903885</td><td>3.666446</td><td>3.666446</td></tr>
<tr><td>22</td><td>65</td><td>65</td><td>20.372139</td><td>20.372139</td><td>1.704241</td><td>1.704241</td><td>6.272548</td><td>6.272548</td><td>3.727655</td><td>3.727655</td><td>8.194598</td><td>8.194598</td><td>4.683368</td><td>4.683368</td></tr>
<tr><td>384</td><td>65</td><td>65</td><td>27.372871</td><td>27.372871</td><td>3.163349</td><td>3.163349</td><td>3.850949</td><td>3.850949</td><td>4.351502</td><td>4.351502</td><td>9.676436</td><td>9.676436</td><td>3.756765</td><td>3.756765</td></tr>
<tr><td>385</td><td>66.058207</td><td>66.058207</td><td>27.880973</td><td>27.880973</td><td>1.516116</td><td>1.516116</td><td>1.836133</td><td>1.836133</td><td>4.136069</td><td>4.136069</td><td>5.015868</td><td>5.015868</td><td>4.170774</td><td>4.170774</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1's means and SDs are the generator's parameters.** The spreadsheet's means differ from
   Table 1 by -0.45 (BMI, -2.1 standard errors) to +0.14 (Age); the other five by 0.08 or less.
   The SDs of the six non-Age columns are within 0.07 of the printed ones.
2. **Age.** The spreadsheet's SD is 5.68 against the printed 6.3, and its range is 65 to 87.51
   against the printed 65-90. Both follow from the 43 values held at 65.
3. **Scores outside their scales.** Table 1 labels functional mobility "score 1-5", pain level
   "score 0-10", mental health status "score 1-5" and physiotherapy satisfaction "score 1-5". The
   spreadsheet has 22 functional mobility values outside 1-5, 13 pain values outside 0-10 (10
   negative), 58 mental health values outside 1-5 and 59 satisfaction values above 5. None of the
   1,536 cells in these four columns is a whole number. Chronic pain duration has 13 negative values
   (minimum -4.57 years).
4. **No relationship between the columns.** The 21 correlations among the seven numeric columns
   have a largest |r| of 0.102, and 20 of them are below 0.10 in absolute value.
5. **Categorical counts equal Table 1's.** The counts of living situation, marital status,
   education level, smoking status and exercise frequency in the spreadsheet are identical to the
   Total column counts of Table 1 (for example 154 / 176 / 54 for living situation).
6. **Other counts do not.** The spreadsheet's primary chronic disease column (arthritis 95,
   osteoporosis 71, COPD 49, diabetes 58, hypertension 111; one value per row) differs from Table 1's
   disease counts (150 / 112 / 78 / 92 / 176, which sum to 608). Each of the six physiotherapy-type columns has all 384 rows filled, and its counts
   differ from the corresponding row of Table 2 (for example strength training: 37 / 91 / 73 / 92
   / 91 in the spreadsheet, 36 / 87 / 70 / 88 / 88 in Table 2).

## Not explained

- **The twelve categorical columns.** Observation 7 of `checks.py` searched seed 0's stream at
  every word offset up to 30,000 for `np.random.choice(..., p=...)` (sorting the draws never
  separates the categories into runs: the best column has 180 category changes against the 2-4 a
  match needs) and for `choice` or `randint` without `p` (no start explains more than 11 rows). It
  tried `np.random.shuffle` of a list built from the printed counts (Living Situation and Marital
  Status, offsets up to 8,000) and seeds 0-19,999 for Living Situation. Nothing matched. Other
  generators, seeds or recipes, or values not drawn from a generator, remain possible.
- **Why five columns have exactly Table 1's counts.** The spreadsheet may have been built from the
  table or the table from the spreadsheet; neither direction can be shown here.
- **Table 1 and the spreadsheet disagree** on disease counts and age range; Table 2 disagrees with
  the six physiotherapy columns (observations 2 and 6).
- **Variables absent from the spreadsheet.** It has no sex or gender, falls, session frequency or
  duration, or outcome-change columns, so Table 1's men and women columns, Table 3's correlations,
  Figures 1-3 and the regression results cannot be recomputed from it.
- **Why the cells have 16 digits** and no rounding, for variables the paper describes as survey
  scores.

## Open checks

- The Data availability statement points to the Zenodo deposit 10.5281/zenodo.10781036. It was not
  fetched; whether it holds the same table, or different data, is not known.

## Technical notes

- `numpy_legacy:normal` draws with the polar method, two uniform doubles per attempt, and each
  call returns values in pairs. 384 is even, so every column starts on a pair boundary and the
  seven calls are the same stream as one call for 2,688 values.
- The detector names the generator `numpy_legacy:normal:even`.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Related reproductions

The authors share an affiliation (Program of Physical Therapy, King Khalid University, Abha).
The flagged papers below share authors; whether their findings relate to this one was not examined.

- Related flagged paper (no reproduction repo yet): Alkhamis B. A., et al. *PLOS ONE* 2024,
  doi:10.1371/journal.pone.0298625; shared authors Alkhamis, Reddy, Alahmari, Alshahrani, Koura,
  Mukherjee, Elrefaey.
- Related flagged paper (no reproduction repo yet): Reddy R. S., et al. *PeerJ* 2024,
  doi:10.7717/peerj.17630; shared authors Reddy, Alshahrani, ALMohiza, Alkhamis, Tedla, Koura,
  Mukherjee, Alnakhli.
- Related flagged paper (no reproduction repo yet): Alkhamis B. A., et al. *J Orthop Surg Res* 2025,
  doi:10.1186/s13018-025-05572-y; shared authors Alkhamis, Elrefaey, Alahmari, Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy R. S., et al. *PeerJ* 2025,
  doi:10.7717/peerj.20372; six shared authors including Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis B. A., et al. *Front Psychiatry* 2025,
  doi:10.3389/fpsyt.2025.1610894; nine shared authors including Reddy.
- Related flagged paper (no reproduction repo yet): Kandakurti P. K., et al. *Front Bioeng
  Biotechnol* 2025, doi:10.3389/fbioe.2025.1622679; seven shared authors including Reddy.
- Related flagged papers (no reproduction repo yet), each sharing Reddy and one or two more
  authors: doi:10.1186/s13018-025-05683-6, 10.1186/s13018-025-06054-x, 10.1371/journal.pone.0323457,
  10.3389/fmed.2026.1760680, 10.3389/fnagi.2025.1615399, 10.3389/fneur.2025.1601778,
  10.3389/fped.2025.1595125, 10.3389/fpubh.2025.1497079.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.XLSX [Sheet1], column 'BMI' | `np.random.seed(0)`, then `np.random.normal(27.8, 4.2, 768)` | — | 384–767 | 384 of 384 |
| F1B2 | Table_1.XLSX [Sheet1], column 'Functional Mobility' | `np.random.seed(0)`, then `np.random.normal(3.2, 1.1, 1152)` | — | 768–1151 | 384 of 384 |
| F1B3 | Table_1.XLSX [Sheet1], column 'Pain Level' | `np.random.seed(0)`, then `np.random.normal(4.5, 2.3, 1536)` | — | 1152–1535 | 384 of 384 |
| F1B4 | Table_1.XLSX [Sheet1], column 'Mental Health Status' | `np.random.seed(0)`, then `np.random.normal(3.8, 1.2, 1920)` | — | 1536–1919 | 384 of 384 |
| F1B5 | Table_1.XLSX [Sheet1], column 'Chronic Pain Duration' | `np.random.seed(0)`, then `np.random.normal(5.4, 3.2, 2304)` | — | 1920–2303 | 384 of 384 |
| F1B6 | Table_1.XLSX [Sheet1], column 'Physiotherapy Satisfaction' | `np.random.seed(0)`, then `np.random.normal(4.1, 1, 2688)` | — | 2304–2687 | 384 of 384 |
| F1B7 | Table_1.XLSX [Sheet1], column 'Age' | `np.random.seed(0)`, then `np.random.normal(72.5, 6.3, 384)` | — | 0–383 | 341 of 341 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Table_1.csv` | the spreadsheet `Table_1.XLSX`, transcribed (384 rows, 19 columns) |
| `replay.py` | regenerates the seven numeric columns with NumPy and compares every cell |
| `compare.csv` | written by `replay.py`: published, generated and diff per numeric cell |
| `checks.py` | the supporting observations and the stream searches |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declare financial support was received for the research, authorship, and/or publication of this article. The authors extend their appreciation to the Deanship of Scientific Research and Graduate studies at King Khalid University for funding this work through a large group Research project under grant number: RGP. 2/23/45."
