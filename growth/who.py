"""WHO growth standards: LMS tables, z-scores and percentiles.

Every number in growth/reference/*.csv comes straight out of the WHO published
tables (L, M, S per month of age, per sex). Nothing here is fitted, averaged or
hand-typed. See README.md for the exact table and version behind each file.

The maths is the WHO LMS method:

    z = ((value / M) ** L - 1) / (L * S)          for L != 0
    z = ln(value / M) / S                          for L == 0

and, past 3 SD, WHO's linear extrapolation using the 2 SD and 3 SD cut-offs
rather than the raw LMS curve, so extreme values do not run away.
"""

from __future__ import annotations

import csv
import math
import os

REF_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference")

# indicator -> sex -> csv file
FILES = {
    "wfa": {"Boy": "wfa_boys_0_5.csv", "Girl": "wfa_girls_0_5.csv"},
    "lhfa": {"Boy": "lhfa_boys_0_5.csv", "Girl": "lhfa_girls_0_5.csv"},
    "bfa": {"Boy": "bfa_boys_0_5.csv", "Girl": "bfa_girls_0_5.csv"},
    "hfa": {"Boy": "hfa_boys_5_19.csv", "Girl": "hfa_girls_5_19.csv"},
    "bmi": {"Boy": "bmi_boys_5_19.csv", "Girl": "bmi_girls_5_19.csv"},
}

# The age range each indicator is published for, in months.
RANGES = {
    "wfa": (0, 60),
    "lhfa": (0, 60),
    "bfa": (0, 60),
    "hfa": (61, 228),
    "bmi": (61, 228),
}

LABELS = {
    "wfa": "Weight for age",
    "lhfa": "Height for age",
    "bfa": "BMI for age",
    "hfa": "Height for age",
    "bmi": "BMI for age",
}

SOURCES = {
    "wfa": "WHO Child Growth Standards (2006), weight-for-age, 0-5 years",
    "lhfa": "WHO Child Growth Standards (2006), length/height-for-age, 0-5 years",
    "bfa": "WHO Child Growth Standards (2006), BMI-for-age, 0-5 years",
    "hfa": "WHO Growth Reference (2007), height-for-age, 5-19 years",
    "bmi": "WHO Growth Reference (2007), BMI-for-age, 5-19 years",
}

_TABLES: dict[tuple[str, str], dict[int, tuple[float, float, float]]] = {}


def _load(indicator: str, sex: str) -> dict[int, tuple[float, float, float]]:
    key = (indicator, sex)
    if key in _TABLES:
        return _TABLES[key]
    path = os.path.join(REF_DIR, FILES[indicator][sex])
    table: dict[int, tuple[float, float, float]] = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            table[int(row["month"])] = (float(row["L"]), float(row["M"]), float(row["S"]))
    if not table:
        raise RuntimeError(f"empty WHO table: {path}")
    _TABLES[key] = table
    return table


def _lms_at(indicator: str, sex: str, age_months: float) -> tuple[float, float, float]:
    """L, M, S for a fractional age, linearly interpolated between months."""
    table = _load(indicator, sex)
    lo, hi = RANGES[indicator]
    age = min(max(age_months, lo), hi)
    lower = int(math.floor(age))
    upper = int(math.ceil(age))
    if lower == upper:
        return table[lower]
    frac = age - lower
    a, b = table[lower], table[upper]
    return tuple(a[i] + (b[i] - a[i]) * frac for i in range(3))  # type: ignore[return-value]


def value_at_z(indicator: str, sex: str, age_months: float, z: float) -> float:
    """The measurement sitting at a given z-score (used to draw the curves)."""
    L, M, S = _lms_at(indicator, sex, age_months)
    if abs(L) < 1e-9:
        return M * math.exp(S * z)
    return M * ((1.0 + L * S * z) ** (1.0 / L))


def zscore(indicator: str, sex: str, age_months: float, value: float) -> float:
    """WHO z-score for one measurement. Value is kg, cm or BMI depending."""
    if value is None or value <= 0:
        raise ValueError("measurement must be positive")
    L, M, S = _lms_at(indicator, sex, age_months)

    if abs(L) < 1e-9:
        z = math.log(value / M) / S
    else:
        z = (((value / M) ** L) - 1.0) / (L * S)

    # WHO's adjustment past 3 SD: extrapolate linearly from the 2 SD and 3 SD
    # cut-offs instead of following the LMS curve into the tail.
    if z > 3.0:
        sd3 = value_at_z(indicator, sex, age_months, 3.0)
        sd2 = value_at_z(indicator, sex, age_months, 2.0)
        if sd3 != sd2:
            z = 3.0 + (value - sd3) / (sd3 - sd2)
    elif z < -3.0:
        sd3 = value_at_z(indicator, sex, age_months, -3.0)
        sd2 = value_at_z(indicator, sex, age_months, -2.0)
        if sd2 != sd3:
            z = -3.0 + (value - sd3) / (sd2 - sd3)
    return z


def percentile(z: float) -> float:
    """Percentile for a z-score, from the normal distribution."""
    return 100.0 * 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def percentile_label(z: float) -> str:
    p = percentile(z)
    if p < 0.1:
        return "<0.1st"
    if p > 99.9:
        return ">99.9th"
    return f"{p:.0f}th" if p >= 1 else f"{p:.1f}th"


# WHO's own cut-offs. These are the published classification boundaries, not
# thresholds invented here. Weight-for-age has no "overweight" category in WHO;
# BMI-for-age is the indicator WHO uses above the median.
_CUTS = {
    "wfa": [
        (-3.0, "Severely underweight"),
        (-2.0, "Underweight"),
        (2.0, "Within the usual range"),
        (math.inf, "Above the usual range"),
    ],
    "lhfa": [
        (-3.0, "Severely stunted"),
        (-2.0, "Stunted"),
        (math.inf, "Within the usual range"),
    ],
    "hfa": [
        (-3.0, "Severely stunted"),
        (-2.0, "Stunted"),
        (math.inf, "Within the usual range"),
    ],
    "bfa": [
        (-3.0, "Severely wasted"),
        (-2.0, "Wasted"),
        (1.0, "Within the usual range"),
        (2.0, "Possible risk of overweight"),
        (3.0, "Overweight"),
        (math.inf, "Obese"),
    ],
    "bmi": [
        (-3.0, "Severely wasted"),
        (-2.0, "Wasted"),
        (1.0, "Within the usual range"),
        (2.0, "Possible risk of overweight"),
        (3.0, "Overweight"),
        (math.inf, "Obese"),
    ],
}


def classify(indicator: str, z: float) -> str:
    for cut, label in _CUTS[indicator]:
        if z < cut:
            return label
    return _CUTS[indicator][-1][1]


def indicators_for(age_months: float) -> list[str]:
    """Which indicators WHO publishes for this age."""
    if age_months < 0:
        return []
    if age_months <= 60:
        return ["wfa", "lhfa", "bfa"]
    if age_months <= 228:
        return ["hfa", "bmi"]
    return []


def bmi(weight_kg: float, height_cm: float) -> float:
    h = height_cm / 100.0
    return weight_kg / (h * h)


def age_in_months(dob, on) -> float:
    """Fractional age in months between two dates (WHO's 30.4375-day month)."""
    return (on - dob).days / 30.4375


def curve(indicator: str, sex: str, start_month: int, end_month: int) -> list[dict]:
    """Percentile curves for charting: one row per month with p3..p97."""
    lo, hi = RANGES[indicator]
    start = max(lo, int(start_month))
    end = min(hi, int(end_month))
    rows = []
    for month in range(start, end + 1):
        rows.append(
            {
                "month": month,
                "p3": round(value_at_z(indicator, sex, month, -1.88079), 2),
                "p15": round(value_at_z(indicator, sex, month, -1.03643), 2),
                "p50": round(value_at_z(indicator, sex, month, 0.0), 2),
                "p85": round(value_at_z(indicator, sex, month, 1.03643), 2),
                "p97": round(value_at_z(indicator, sex, month, 1.88079), 2),
            }
        )
    return rows
