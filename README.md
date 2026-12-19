# Child Growth Tracker

A small Streamlit app for parents: one child profile, a saved history of weight
and height measurements, and WHO growth-standard z-scores and percentiles with
a chart.

This is a rewrite of the original single-file `app.py`. What changed and why is
at the bottom.

## Screens

- **Menu** – four cards: Growth & Vitals, Diet & Activities, Vaccinations, Profile.
- **Growth & Vitals** – add a measurement (date, weight, height), see it scored
  against the WHO reference, see the history and a growth chart.
- **Diet & Activities** – milestones per age, then 8-9 activities and 8 food
  ideas for that age, each with an illustration, tags and instructions.
- **Vaccinations** – the original schedule and aftercare text, unchanged.
- **Profile** – child's name, date of birth and sex. Age is always calculated
  from the date of birth.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

The included `.devcontainer` already opens port 8501 and runs the app.

Tests:

```bash
python -m unittest discover -s tests -v
```

## Growth data: exactly which WHO tables

Every number in `growth/reference/` was copied out of a WHO published file. No
value in this repository is estimated, interpolated by hand, or remembered.

| File | Indicator | Ages | WHO source |
| --- | --- | --- | --- |
| `wfa_boys_0_5.csv`, `wfa_girls_0_5.csv` | Weight-for-age | 0–60 months | WHO Child Growth Standards (2006), weight-for-age, 0–5 years |
| `lhfa_boys_0_5.csv`, `lhfa_girls_0_5.csv` | Length/height-for-age | 0–60 months | WHO Child Growth Standards (2006), length/height-for-age, 0–5 years |
| `bfa_boys_0_5.csv`, `bfa_girls_0_5.csv` | BMI-for-age | 0–60 months | WHO Child Growth Standards (2006), BMI-for-age, 0–5 years |
| `hfa_boys_5_19.csv`, `hfa_girls_5_19.csv` | Height-for-age | 61–228 months | WHO Growth Reference (2007), height-for-age, 5–19 years |
| `bmi_boys_5_19.csv`, `bmi_girls_5_19.csv` | BMI-for-age | 61–228 months | WHO Growth Reference (2007), BMI-for-age, 5–19 years |

Downloaded from:

- https://www.who.int/tools/child-growth-standards/standards/weight-for-age
  (`wfa_boys_0-to-5-years_zscores.xlsx`, `wfa_girls_0-to-5-years_zscores.xlsx`)
- https://www.who.int/tools/child-growth-standards/standards/length-height-for-age
  (`lhfa_boys_0-to-2-years_zscores.xlsx`, `lhfa_boys_2-to-5-years_zscores.xlsx`,
  and the girls equivalents)
- https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators/body-mass-index-for-age/expanded-tables/
  (`bfa-boys-zscore-expanded-tables.xlsx`, `bfa-girls-zscore-expanded-tables.xlsx`)
- https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/height-for-age
  (`hfa-boys-z-who-2007-exp.xlsx`, `hfa-girls-z-who-2007-exp.xlsx`)
- https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age
  (`bmi-boys-z-who-2007-exp.xlsx`, `bmi-girls-z-who-2007-exp.xlsx`)

Notes on the extraction, so it can be checked:

- Each CSV holds the WHO **L, M and S** columns per month of age and per sex.
  Only those three columns are kept; the SD columns in the WHO files are
  recomputed from them at runtime, which is also how the tests check the tables.
- Length/height 0–5 is two WHO tables: months 0–23 come from the 0–2 years table
  (recumbent length) and months 24–60 from the 2–5 years table (standing
  height). WHO switches measurement at 24 months, which is why the two tables
  differ by about 0.7 cm at the overlap. The app interpolates between months, so
  ages between 23 and 24 months blend the two; the effect is under 0.2 SD.
- BMI-for-age 0–5 is only published by WHO as a **daily** table (0–1856 days).
  The CSV keeps one row per month, taken from the daily row nearest each month
  boundary. BMI changes slowly, so the error is negligible, but it is a
  resampling and it is stated here rather than hidden.
- The WHO 5–19 weight-for-age reference (5–10 years) exists **only as PDF** on
  WHO's site, with no machine-readable L, M, S. It is therefore **not** included.
  From 5 years the app scores height-for-age and BMI-for-age, which is what WHO
  recommends for this age group anyway. Weight-for-age stops at 60 months in the
  app for that reason, not by accident.

## How the numbers are computed

WHO's LMS method (`growth/who.py`):

```
z = ((value / M) ** L - 1) / (L * S)     when L != 0
z = ln(value / M) / S                    when L == 0
```

Past ±3 SD the app switches to WHO's linear extrapolation from the 2 SD and 3 SD
cut-offs instead of following the LMS curve into the tail, which is what WHO's
own software does. Percentiles come from the normal distribution of the z-score.

The classification labels are WHO's published cut-offs, not thresholds invented
here. They are also **not the same in the two age ranges**, because WHO
classifies the two references differently:

| Indicator | Age | Labels |
| --- | --- | --- |
| weight-for-age | 0-5 y | below -2 z underweight, below -3 z severely underweight. WHO has no overweight category here - BMI-for-age is the indicator above the median. |
| height-for-age | 0-5 y | below -2 z stunted, below -3 z severely stunted |
| height-for-age | 5-19 y | below -2 z stunted, below -3 z severely stunted, above +3 z very tall for age |
| BMI-for-age | 0-5 y | below -2 z wasted, above +2 z overweight, above +3 z obese |
| BMI-for-age | 5-19 y | below -2 z thinness, above +1 z overweight, above +2 z obese |

The 5-19 BMI thresholds are deliberately lower than the under-5 ones. Applying
the under-5 labels to a teenager would tell a 14-year-old at +1.5 z that they
are in the usual range when WHO calls that overweight.

Cut-offs are strict inequalities, as WHO states them: a measurement exactly on
-2 z is not stunting and exactly on +1 z is not overweight. The tests pin that
behaviour.

A percentile is not a verdict. Half of healthy children are below the 50th
percentile by definition, and one measurement is not a growth trend. The growth
screen says so in plain words.

## Storage

`storage.py` uses a single SQLite file, `data/child_tracker.db`, with two
tables: `child` (one row: name, date of birth, sex) and `measurement` (date,
weight, height).

What that means honestly:

- It **does** survive a browser refresh, a closed tab, and a restart of the
  Streamlit server on the same machine.
- It **does not** survive anything that wipes the disk. On Streamlit Community
  Cloud every redeploy or reboot starts a fresh container, so the database goes
  with it. A GitHub Codespace rebuild does the same.
- There is **no login and no per-user isolation**. Everyone who opens a deployed
  copy of this app sees and edits the same child profile. That is fine for a
  personal tool on your own machine and not fine for a public deployment. The
  profile screen says so, in the app, not only here.
- Connections are opened per call and always closed, with WAL journalling and a
  busy timeout, so two tabs (or two visitors) do not hit "database is locked".
- Values are checked before they are stored: a weight outside 0.5-150 kg, a
  height outside 25-220 cm, a date before birth or in the future, or a blank
  measurement is refused with a sentence that says what to fix. The form keeps
  what was typed so the correction is one edit.
- To keep the data somewhere that survives, set `CHILD_TRACKER_DB` to a path on
  a mounted volume, or replace `storage.py` with a hosted database (Supabase or
  Postgres via `st.connection`) plus a login.


## Activities and food: what is on that screen

The screen is organised by **developmental stage**, not by month, because a
7-month-old and a 9-month-old do the same things. Eleven stages cover the 27
ages the menu offers (0-1 month, 2-3 months, 4-6 months, 7-9 months, 10-12
months, 1-2 years, 2-3 years, 3-5 years, 5-8 years, 8-12 years, 12-16 years).
Every age shows the full set for its stage: **96 activities and 88 food items**
in total, 8-9 of each per age.

Each activity carries:

- a **type** - Physical (movement, strength, coordination), Mental (attention,
  language, problem solving) or Social (turn taking, imitation, feelings);
- a **cost tag** - see below;
- **what to do**, in one or two sentences a parent can act on today.

Each food item carries a cost tag, a preparation method written as steps rather
than a name, and the infant rules the app keeps: no juice and no honey under 12
months, no added salt or sugar for infants, and everything cut, grated or mashed
small enough not to choke on.

### Cost tags

| Tag | Meaning |
| --- | --- |
| **Free** | Nothing to buy. Uses what is already in the house or outdoors. |
| **Cheap** | A small purchase, roughly the price of a loaf of bread or less. |
| **Any budget** | Costs more, or needs something you may not already own. |

The tags are set per item, not per age. Every stage has at least one free and
one cheap activity and at least one free food, and most stages have far more
than that, so the screen is usable in a household with very little money. The
"any budget" items are extras, never the only option.

### Images

Food items show a **real photograph** from Wikimedia Commons where one has been
sourced and licence-checked, and a drawn pixel illustration where it has not.
The photographs live in `assets/photos/`, with the file, author, licence and
source URL for every one of them in `CREDITS.md`. Nothing is hotlinked and
nothing is generated: if a photo could not be sourced cleanly the item keeps the
illustration rather than a fake picture.

The 27 illustrations live in `assets/icons/` and are drawn in code by
`tools/build_assets.py` (Pillow, 16x16 pixels upscaled 4x).

## Vaccinations: where every line comes from

**The schedule** is Egypt's national childhood immunisation schedule, published
by UNICEF Egypt as "الجدول الزمني لتطعيمات الطفولة":
https://www.unicef.org/egypt/media/11676/file (Arabic, one page, published for
the Ministry of Health and Population EPI programme).

The school-age rows were confirmed against the Ministry's own statement on the
2026/2027 school programme, reported by Youm7 on 13 December 2026
(https://www.youm7.com/story/2026/12/13/7652574): meningococcal AC in Grade 1
primary and Grade 1 preparatory, and the adult diphtheria-tetanus (Td) in Grade 2
and Grade 4 primary. The UNICEF table's school-age rows are an OCR of a printed
table and are partly garbled, which is why the second source was needed.

**Side effects and aftercare** come from the NHS page for that vaccine, copied
rather than paraphrased, with the page's own review date shown in the app:

| Vaccine | Source | Reviewed |
| --- | --- | --- |
| Hepatitis B | https://www.nhs.uk/vaccinations/hepatitis-b-vaccine/ | 19 March 2024 |
| Pentavalent / 6-in-1 | https://www.nhs.uk/vaccinations/6-in-1-vaccine/ | 26 June 2023 |
| MMR | https://www.nhs.uk/vaccinations/mmr-vaccine/ | 8 March 2024 |
| DTP booster | https://www.nhs.uk/vaccinations/4-in-1-preschool-booster-vaccine/ | 13 December 2023 |
| Meningococcal AC | https://www.nhs.uk/vaccinations/menacwy-vaccine/ | 28 February 2024 |
| Td (diphtheria, tetanus) | https://www.nhs.uk/vaccinations/4-in-1-preschool-booster-vaccine/ | 13 December 2023 |

What is **not** covered, on purpose:

- **BCG** and **oral polio** are in the schedule but have no detail panel: no
  verified source for their side effects and aftercare was used for this app, and
  nothing was written from memory. The screen says so under the table.
- **Pneumococcal and rotavirus** were in the old app's list and are **not** in
  Egypt's national EPI schedule, so they were removed rather than left in a
  schedule that is presented as the national one.
- No dose, temperature threshold or medicine dose appears anywhere that is not
  written on one of the pages above.

## Content that was left alone on purpose

These are known issues in the original content. They were not changed here
because fixing them means changing medical or dietary advice, which needs a
source and a decision, not a quiet edit.

- **The vaccination screen is now sourced** - see the Vaccinations section
  above. It still has no due dates and no record of doses given, because it is
  not tied to the child's date of birth yet.
- **Chamomile tea at 6 months and date-based sweeteners** in infancy are in the
  original diet text with no source.
- **Choking-hazard advice is inconsistent** in the original text: grapes are cut
  lengthwise at 3 years but only "washed" at 8, and whole almonds, whole cherry
  tomatoes and popcorn appear for ages where they are usually advised against.
- **Calorie ranges are unsourced**, and the original code parsed them back out of
  the display string with a regex.
- **The old `placehold.co` images are gone**, replaced by the drawn set in
  `assets/icons/`.

## What changed from the original app

1. **The growth engine.** The hand formulas and the hand-typed height table are
   gone. Age comes from the date of birth, in fractional months; measurements
   are scored with the WHO LMS tables above; the app shows z-score, percentile
   and a WHO-labelled category instead of "Underweight / Shorter than average".
   This also removes the `round(age)` bug that compared a 4.9-year-old against
   the 5-year table and called a normal child short.
2. **The infant milk prescription** (`150 ml × kg`, "every 4 hours") is not
   shown any more. It was a rough rule of thumb presented as a feeding schedule.
3. **Persistence.** Profile and measurements are saved in SQLite and drawn as a
   chart. Refreshing no longer loses anything.
4. **The menu.** The wheel CSS never applied, because Streamlit renders each
   `st.markdown` and each `st.button` in its own container, so `.wheel-btn button`
   matched nothing and the "wheels" were plain rectangles. The menu is now a
   keyed-container card grid (`st.container(key="menu_grid")`), verified at
   390 px wide, with no hover spin.
5. **Escaping.** The child's name was interpolated into an `unsafe_allow_html`
   heading. It is escaped now, and whitespace-only names are rejected.
6. **Juice under 12 months.** The Drinks tab recommended diluted orange, apple,
   guava, carrot and strawberry juice for 7–11 month olds while the same screen
   warned that juice is not allowed under 1 year. The juice items were removed
   for those ages; water and milk are unchanged, and nothing was invented to
   replace them.
7. **Structure.** The 437 lines of inline content moved to `content.py`, the
   growth maths to `growth/who.py`, storage to `storage.py`. `app.py` is now UI
   only, which makes the maths testable — `tests/test_who.py` checks the tables
   against WHO's own printed SD values.
8. **Version pins.** `streamlit==1.65.0`, `pandas==2.3.3`, `altair==6.2.2`. The
   CSS targets Streamlit's internal `data-testid` attributes and the app imports
   pandas and altair directly, so all three are declared rather than arriving
   implicitly as Streamlit dependencies.

## Limits

- One child per installation. No accounts, no multi-child, no sharing.
- English only.
- No head circumference, weight-for-length or growth velocity — WHO publishes
  tables for all of them, but this app only covers the three indicators above.
- Not a medical device and not a diagnosis.
