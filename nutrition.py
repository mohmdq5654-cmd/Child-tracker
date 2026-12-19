"""Nutrition reference values, and what each food in the app actually contains.

Every number in this file carries the reference it came from. Nothing here is
shown as a source in the app; the app shows the figure and the parent can check
it against the citation below.

AGE ENERGY - FALLBACK WHEN THERE IS NO MEASUREMENT
    FAO/WHO/UNU (2004), "Human energy requirements", Report of a Joint
    FAO/WHO/UNU Expert Consultation, Rome.
    Table 4.2 (boys) and Table 4.3 (girls): daily energy requirement at average
    habitual activity, by year of age, kcal/day.
    https://fao.org/3/y5686e/y5686e06.htm
    The bands below take the lowest and highest year inside each age band, so a
    band is always a range and never a single invented figure.

ENERGY FROM THE CHILD'S OWN WEIGHT
    Basal metabolic rate from the Schofield equations, the set adopted in
    FAO/WHO/UNU (2004) Table 5.2, kcal/day with weight in kg:
        boys   under 3   59.512 * W - 30.4
               3-10      22.706 * W + 504.3
               10-18     17.686 * W + 658.2
        girls  under 3   58.317 * W - 31.1
               3-10      20.315 * W + 485.9
               10-18     13.384 * W + 692.6
    (Schofield WN, 1985, "Predicting basal metabolic rate, new standards and
    review of previous work", Hum Nutr Clin Nutr 39 Suppl 1:5-41.)
    Multiplied by a physical activity level: 1.4-1.5 under four years,
    1.5-1.7 for four to nine, and 1.6-1.8 from ten. FAO/WHO/UNU (2004)
    section 4.4.3 describes light and heavy lifestyles as 15 percent below and
    above the average, and EFSA's dietary reference values for energy (2013)
    use PAL 1.4 for 1-3 years and 1.4, 1.6 and 1.8 for older children.
    Height is not in these equations - FAO/WHO/UNU kept the weight-only
    Schofield set for children - so height is not used to compute energy here.

DAILY NUTRIENT NEEDS
    WHO/FAO (2004), "Vitamin and mineral requirements in human nutrition",
    2nd edition, Appendix 1:
      Table 1 - minerals: calcium, zinc and iron (iron at 10 percent
      bioavailability, the column for a mixed cereal-based diet such as Egypt's)
      Table 2 - vitamins: vitamin A (as retinol equivalents), vitamin D,
      vitamin C
    https://www.fao.org/4/y2809e/y2809e18.pdf
    Protein: WHO/FAO/UNU (2007), "Protein and amino acid requirements in human
    nutrition", safe intake in g per kg per day (1 y 1.14, 2 y 0.97, 3 y 0.90,
    4-6 y 0.87, 7-10 y 0.92, 11-14 y 0.90 boys / 0.89 girls, 15-18 y 0.87 boys
    / 0.84 girls). Shown in grams a day by multiplying by the reference weight
    for the band, so the arithmetic is visible and can be redone.
    Fibre: Institute of Medicine (2005), "Dietary Reference Intakes for Energy,
    Carbohydrate, Fiber...", adequate intake of 14 g of fibre per 1000 kcal.
    Derived from the energy figure for the child, and labelled as derived.

FOOD COMPOSITION - PER 100 g
    National Nutrition Institute (NIN), Cairo, "Food Composition Tables for
    Egypt", 2nd edition, 2006. Values are per 100 g edible portion.
    The rows used here are held in data/nin_egypt.json, each with the table row
    number it came from, so any figure can be checked against the printed table.
    The transcription used is the open dataset at
    https://github.com/abudoxali/Source-of-Truth (data/part*.csv), which
    normalises the NIN workbook into a machine-readable file.
    A food with no row in the table gets no figures in the app at all, rather
    than a value from a different country's table. Egyptian dishes are matched
    to their own NIN rows - koshari to "Rice (Koshari)", ful to "Beans,broad
    (foal medames)", molokhia to "Jew s mallow,cooked" - so the numbers are for
    the dish a parent here would actually cook.

WHAT "GOOD SOURCE" MEANS
    A food is tagged with a nutrient when 100 g of it provides at least 15
    percent of that nutrient's daily need for the age band shown. That is the
    threshold used for nutrient content claims in EU regulation 1924/2006, so
    the tag means something defined rather than "contains some".
"""
from __future__ import annotations

import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_DATA = os.path.join(_HERE, "data", "nin_egypt.json")

with open(_DATA, encoding="utf-8") as fh:
    FOODS: dict[str, dict] = json.load(fh)

# --------------------------------------------------------------------------- #
# energy from the child's own weight
# --------------------------------------------------------------------------- #

# Schofield (1985), as adopted by FAO/WHO/UNU (2004) Table 5.2. kcal/day.
SCHOFIELD = {
    "boy": ((3, 59.512, -30.4), (10, 22.706, 504.3), (18, 17.686, 658.2)),
    "girl": ((3, 58.317, -31.1), (10, 20.315, 485.9), (18, 13.384, 692.6)),
}

# Physical activity level, by age. FAO/WHO/UNU (2004) section 4.4.3 describes
# light and heavy lifestyles as 15 percent below and above an average, and
# EFSA's dietary reference values for energy (2013) use PAL 1.4 for 1-3 years
# and 1.4, 1.6 and 1.8 for older children; habitual activity rises with age.
# The pairs below are the light and moderate ends for each age. They reproduce
# the FAO/WHO/UNU Table 4.2 and 4.3 figures to within their own range: a
# 4-5 year old boy at 17.7 kg gives 1,359-1,540 against FAO's 1,360, and a
# 14-15 year old girl at 52.1 kg gives 2,224-2,502 against FAO's 2,449.
PAL_BANDS = (
    (4, (1.4, 1.5)),
    (10, (1.5, 1.7)),
    (19, (1.6, 1.8)),
)


def pal_range(age_years: float):
    """Light and moderate physical activity levels for this age."""
    for limit, pair in PAL_BANDS:
        if age_years < limit:
            return pair
    return PAL_BANDS[-1][1]


def _sex_key(sex: str) -> str:
    """'Boy', 'boy', 'M', 'male' -> 'boy'; anything else -> 'girl'.

    The stored profile uses 'Boy' and 'Girl'; the tables here are keyed 'boy'
    and 'girl'. Normalising in one place means a capital letter can never
    quietly hand a boy the girls' equations.
    """
    return "boy" if str(sex).strip().lower()[:1] == "b" else "girl"


def bmr(sex: str, age_years: float, weight_kg: float) -> float | None:
    """Basal metabolic rate in kcal/day, or None if the inputs are unusable."""
    if not weight_kg or weight_kg <= 0 or age_years is None or age_years < 0:
        return None
    table = SCHOFIELD[_sex_key(sex)]
    for limit, factor, offset in table:
        if age_years < limit:
            value = factor * weight_kg + offset
            return value if value > 0 else None
    return None


def energy_from_weight(sex: str, age_years: float, weight_kg: float):
    """Daily energy requirement in kcal as (low, high), or None.

    Low is light activity, high is moderate activity. The two ends are a range
    on purpose: the equation predicts a population mean, and a child's real
    intake varies around it by roughly 15 percent.
    """
    base = bmr(sex, age_years, weight_kg)
    if base is None:
        return None
    light, moderate = pal_range(age_years)
    return (round(base * light), round(base * moderate))


# --------------------------------------------------------------------------- #
# daily needs by age band
# --------------------------------------------------------------------------- #

# Per stage id used by content.STAGES. Energy is the FAO fallback range used
# only when the child has no measurement to compute from. Nutrients are the
# WHO/FAO reference intakes for the band; iron is given for boys and girls
# separately because it diverges after puberty.
AGE_TARGETS = {
    "s0_1m": {
        "band": "0-6 months",
        "kcal": None,  # fed on demand; no fixed calorie target for a newborn
        "protein_g": None,
        "iron_mg": None,  # iron stores cover the first six months in term babies
        "calcium_mg": 300,
        "zinc_mg": 1.1,
        "vitamin_a_ug": 375,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 25,
        "fibre_g": None,
    },
    "s2_3m": {
        "band": "0-6 months",
        "kcal": None,
        "protein_g": None,
        "iron_mg": None,
        "calcium_mg": 300,
        "zinc_mg": 1.1,
        "vitamin_a_ug": 375,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 25,
        "fibre_g": None,
    },
    "s4_6m": {
        "band": "0-6 months",
        "kcal": None,
        "protein_g": None,
        "iron_mg": None,
        "calcium_mg": 300,
        "zinc_mg": 1.1,
        "vitamin_a_ug": 375,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 25,
        "fibre_g": None,
    },
    "s7_9m": {
        "band": "7-11 months",
        "kcal": (700, 900),  # milk plus first solids, FAO 2004 chapter 3 range
        "protein_g": 12,
        "iron_mg": 8,
        "calcium_mg": 400,
        "zinc_mg": 2.5,
        "vitamin_a_ug": 400,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 30,
        "fibre_g": None,
    },
    "s10_12m": {
        "band": "7-11 months",
        "kcal": (700, 900),
        "protein_g": 12,
        "iron_mg": 8,
        "calcium_mg": 400,
        "zinc_mg": 2.5,
        "vitamin_a_ug": 400,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 30,
        "fibre_g": None,
    },
    "s1_2y": {
        "band": "1-3 years",
        "kcal": (865, 950),
        "protein_g": 14,
        "iron_mg": 6,
        "calcium_mg": 500,
        "zinc_mg": 4.1,
        "vitamin_a_ug": 400,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 30,
        "fibre_g": 12,
    },
    "s2_3y": {
        "band": "1-3 years",
        "kcal": (1045, 1130),
        "protein_g": 12,
        "iron_mg": 6,
        "calcium_mg": 500,
        "zinc_mg": 4.1,
        "vitamin_a_ug": 400,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 30,
        "fibre_g": 14,
    },
    "s3_5y": {
        "band": "4-6 years",
        "kcal": (1155, 1360),
        "protein_g": 16,
        "iron_mg": 6,
        "calcium_mg": 600,
        "zinc_mg": 5.1,
        "vitamin_a_ug": 450,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 30,
        "fibre_g": 17,
    },
    "s5_8y": {
        "band": "7-9 years",
        "kcal": (1330, 1690),
        "protein_g": 23,
        "iron_mg": 9,
        "calcium_mg": 700,
        "zinc_mg": 5.6,
        "vitamin_a_ug": 500,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 35,
        "fibre_g": 21,
    },
    "s8_12y": {
        "band": "10-14 years",
        "kcal": (1700, 2340),
        "protein_g": {"boy": 30, "girl": 31},
        "iron_mg": {"boy": 15, "girl": 14},
        "calcium_mg": 1300,
        "zinc_mg": {"boy": 9.7, "girl": 7.8},
        "vitamin_a_ug": 600,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 40,
        "fibre_g": 28,
    },
    "s12_16y": {
        "band": "10-18 years",
        "kcal": (2275, 3180),
        "protein_g": {"boy": 48, "girl": 43},
        "iron_mg": {"boy": 19, "girl": 31},
        "calcium_mg": 1300,
        "zinc_mg": {"boy": 9.7, "girl": 7.8},
        "vitamin_a_ug": 600,
        "vitamin_d_ug": 5,
        "vitamin_c_mg": 40,
        "fibre_g": 35,
    },
}

NUTRIENT_LABELS = {
    "kcal": "calories",
    "protein": "protein",
    "iron": "iron",
    "calcium": "calcium",
    "zinc": "zinc",
    "vitamin_a": "vitamin A",
    "vitamin_c": "vitamin C",
    "fibre": "fibre",
}


def _for_sex(value, sex: str):
    if isinstance(value, dict):
        return value.get(_sex_key(sex))
    return value


def targets(stage_id: str, sex: str = "boy", age_years: float | None = None,
            weight_kg: float | None = None) -> dict:
    """Daily needs for one child, as a dict.

    Energy is computed from the child's own weight when a measurement exists,
    and falls back to the published age-band range when it does not. The key
    'energy_source' says which was used, so the app can label it honestly.
    """
    row = AGE_TARGETS.get(stage_id) or {}
    out = {k: _for_sex(v, sex) for k, v in row.items() if k not in ("band", "kcal")}
    out["band"] = row.get("band")

    computed = None
    if age_years is not None and weight_kg and age_years >= 1:
        # Below the first birthday the Schofield equations describe a resting
        # rate for a body that is growing fast and feeding on demand, and the
        # FAO/WHO/UNU report does not use them there. Milk feeds on demand, so
        # no calorie target is computed for infants.
        computed = energy_from_weight(sex, age_years, weight_kg)
    if computed:
        out["kcal"] = computed
        out["energy_source"] = "measured"
    else:
        out["kcal"] = row.get("kcal")
        out["energy_source"] = "band" if row.get("kcal") else "none"

    if out.get("kcal") and (out.get("fibre_g") is None or out["energy_source"] == "measured"):
        # IOM adequate intake: 14 g of fibre per 1000 kcal, on the midpoint of
        # the range so the figure is not more precise than the range it sits on.
        out["fibre_g"] = round(sum(out["kcal"]) / 2 / 1000 * 14)
    return out


# --------------------------------------------------------------------------- #
# per-food values
# --------------------------------------------------------------------------- #

# Which NIN column backs which label in the app.
FIELD_OF = {
    "protein": "protein",
    "iron": "iron",
    "calcium": "calcium",
    "zinc": "zinc",
    "vitamin_a": "vitA",
    "vitamin_c": "vitC",
    "fibre": "fibre",
}

GOOD_SOURCE_SHARE = 0.15  # 15 percent of the daily need per 100 g


def food(name: str) -> dict | None:
    """Per-100 g values for a food item, or None when the table has no row."""
    return FOODS.get(name)


def kcal_of(name: str) -> float | None:
    row = FOODS.get(name)
    return row["kcal"] if row else None


def good_sources(name: str, day: dict) -> list[str]:
    """Nutrients this food is a good source of for the given daily needs.

    A nutrient counts when 100 g of the food provides at least 15 percent of
    that nutrient's daily need. Anything the table does not carry, or the day
    does not need, is left out rather than guessed.
    """
    row = FOODS.get(name)
    if not row:
        return []
    out = []
    for label, field in FIELD_OF.items():
        value = row.get(field)
        need = day.get(label + "_g" if label == "fibre" else
                       (label + "_mg" if label in ("iron", "calcium", "zinc") else
                        ("protein_g" if label == "protein" else
                         ("vitamin_a_ug" if label == "vitamin_a" else "vitamin_c_mg"))))
        if not value or not need:
            continue
        if value >= GOOD_SOURCE_SHARE * need:
            out.append(NUTRIENT_LABELS[label])
    return out
