"""Child Growth Tracker.

A Streamlit app for parents: one child profile, a saved history of weight and
height measurements, and WHO growth-standard z-scores and percentiles drawn
from the WHO Child Growth Standards (0-5 years) and the WHO Growth Reference
(5-19 years).

Run with:  streamlit run app.py
"""

from __future__ import annotations

import datetime as dt
import html
import os

import altair as alt
import pandas as pd
import streamlit as st

import content
import development
import nutrition
import storage
import vaccines
from growth import who

st.set_page_config(
    page_title="Child Growth Tracker",
    page_icon="👶",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# The menu cards are ordinary st.button widgets; the class below styles them.
# Streamlit puts every widget in its own container, so styling has to target the
# button element itself inside a keyed container (see st.container(key=...)).
st.markdown(
    """
<style>
    [data-testid="collapsedControl"] { display: none; }
    [data-testid="stSidebar"] { display: none; }

    /* Keep the 2x2 grid on a phone: Streamlit collapses columns to one
       full-width stack below ~640px, which turns the menu into a list. */
    .st-key-menu_grid { max-width: 720px; margin: 0 auto; }
    .st-key-menu_grid [data-testid="stHorizontalBlock"] { flex-wrap: wrap; }
    .st-key-menu_grid [data-testid="stColumn"] {
        flex: 1 1 44% !important;
        width: auto !important;
        min-width: 44% !important;
    }
    /* Streamlit wraps every widget in a fit-content container; stretch it so
       the cards fill their column instead of hugging their label. */
    .st-key-menu_grid [data-testid="stElementContainer"] { width: 100% !important; }
    .st-key-menu_grid [data-testid="stButton"] { width: 100% !important; }
    .st-key-menu_grid [data-testid="stMarkdownContainer"] p { white-space: pre-wrap; }

    .st-key-menu_grid [data-testid="stButton"] button {
        width: 100% !important;
        min-height: 104px;
        border-radius: 18px;
        border: 2px solid #dbe7dd;
        background-color: #ffffff;
        color: #1f2d24;
        font-size: 17px;
        font-weight: 600;
        line-height: 1.3;
        box-shadow: 0 4px 14px rgba(20, 40, 25, 0.07);
        transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
    }
    .st-key-menu_grid [data-testid="stButton"] button:hover {
        border-color: #4CAF50;
        color: #2E7D32;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(20, 40, 25, 0.12);
    }
    .notice {
        border: 1px solid #f0c36d;
        background: #fff8e6;
        color: #5a4300;
        border-radius: 10px;
        padding: 12px 16px;
        font-size: 15px;
        line-height: 1.45;
    }
</style>
""",
    unsafe_allow_html=True,
)

DISCLAIMER = (
    "**This is not a diagnosis.** These numbers come from the WHO growth "
    "standards and describe how one measurement compares with the reference "
    "population. They are not a medical assessment. If a result worries you, "
    "or your child is unwell, feeding poorly, or not growing as you expect, "
    "see your paediatrician."
)


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def age_text(dob: dt.date, on: dt.date) -> str:
    """Age as a parent would say it. Always floors: a child is 11 months old
    until their first birthday, never "12 months" the day before it."""
    days = (on - dob).days
    if days < 0:
        return "not born yet"
    months = who.age_in_months(dob, on)
    if months < 3:
        weeks = days // 7
        if weeks < 1:
            return f"{days} day{'s' if days != 1 else ''}"
        return f"{weeks} week{'s' if weeks != 1 else ''}"
    years = int(months // 12)
    rest = int(months - years * 12)
    if years == 0:
        return f"{rest} month{'s' if rest != 1 else ''}"
    if rest == 0:
        return f"{years} year{'s' if years != 1 else ''}"
    return f"{years} year{'s' if years != 1 else ''} {rest} month{'s' if rest != 1 else ''}"


PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "photos")


def slug_for(name: str, kind: str = "food") -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in name)
    return kind + "-" + "-".join(part for part in cleaned.split("-") if part)[:48]


def photo_for(name: str, kind: str = "food") -> str | None:
    """A real photograph if one has been sourced for this item, else None."""
    path = os.path.join(PHOTO_DIR, f"{slug_for(name, kind)}.jpg")
    return path if os.path.exists(path) else None


def steps_of(text: str) -> list[str]:
    """Split an instruction into the steps a parent actually does."""
    parts = [part.strip() for part in text.replace("; ", ". ").split(". ")]
    return [part for part in parts if part]



# --------------------------------------------------------------------------- #
# nutrition
# --------------------------------------------------------------------------- #

RECENT_WEIGHT_DAYS = 183  # use a weight recorded in the last six months


def child_day(child: dict, stage_id: str) -> dict:
    """Daily needs for this child.

    Energy comes from the child's own weight when there is a recent
    measurement, because the requirement scales with body size and age alone
    does not capture that. Without one it falls back to the published age-band
    range, and says so.
    """
    dob = dt.date.fromisoformat(child["dob"])
    age_years = (dt.date.today() - dob).days / 365.25
    weight = None
    history = storage.measurements(child["id"])
    if history:
        latest = history[-1]
        measured = dt.date.fromisoformat(latest["measured_on"])
        if (dt.date.today() - measured).days <= RECENT_WEIGHT_DAYS:
            weight = latest["weight_kg"]
    day = nutrition.targets(stage_id, child["sex"], age_years, weight)
    day["weight"] = weight
    return day


def _num(value, unit: str) -> str:
    if value is None:
        return "not set"
    if isinstance(value, (int, float)):
        value = round(value, 1)
        value = int(value) if value == int(value) else value
    return f"{value} {unit}"


def nutrition_panel(child: dict, stage_id: str, day: dict) -> None:
    """What this child needs in a day, and where the figures come from."""
    st.subheader("🍽 What a day needs to cover at this age")
    if day.get("kcal"):
        low, high = day["kcal"]
        if day.get("energy_source") == "measured":
            st.markdown(
                f"**Calories: about {low:,}-{high:,} kcal a day.** "
                f"Worked out from the {day['weight']} kg weight on record and "
                f"the child's age and sex, then a light to moderate activity "
                f"range on top. It is an estimate, not a target to hit."
            )
        else:
            st.markdown(
                f"**Calories: about {low:,}-{high:,} kcal a day.** "
                f"This is the published average for the age band. Add a "
                f"measurement on the Growth screen and it will be worked out "
                f"from this child's own weight instead."
            )
    else:
        st.markdown(
            "**Calories: no fixed target.** Milk feeds on demand at this age; "
            "the nutrients below are what the milk is covering."
        )

    # He asked for the nutrient names only, no gram or milligram figures: the
    # daily reference numbers were more precision than a parent needs on a food
    # screen. The values stay in nutrition.py, with their sources.
    chips = " ".join(
        f"<span style='display:inline-block;background:#EEF5EF;color:#2E4A34;"
        f"border-radius:12px;padding:4px 12px;margin:0 6px 6px 0;font-size:13px;"
        f"font-weight:600'>{name}</span>"
        for name in (
            "Protein", "Iron", "Calcium", "Vitamin D", "Zinc",
            "Vitamin A", "Vitamin C", "Fibre",
        )
    )
    st.markdown(
        "<div style='font-size:12px;color:#666;margin-bottom:6px'>"
        "What a day at this age needs to cover</div>" + chips,
        unsafe_allow_html=True,
    )
    st.caption(
        "Reference intakes for the age band, from WHO and FAO. Fibre is "
        "worked out from the calorie figure. Not medical advice: if a child is "
        "losing weight, very tired, or not eating, see a doctor rather than "
        "counting calories."
    )


def nutrition_line(name: str, day: dict) -> str:
    """One line per food item: calories per 100 g, and what it is good for."""
    row = nutrition.food(name)
    if not row:
        return ""
    kcal = row.get("kcal")
    if kcal is None:
        return ""
    tags = nutrition.good_sources(name, day)
    text = f"**≈{int(round(kcal))} kcal per 100 g**"
    if tags:
        text += " · good source of " + ", ".join(tags)
    return text


def go(page: str) -> None:
    st.session_state.page = page


def nearest_age_label(dob: dt.date) -> str:
    """The age band the child has actually reached.

    Flooring, never rounding: an 11.5-month-old must land on 11 Months, not on
    the 1 Year band, because the bands carry age-gated food rules (no juice and
    no cow's milk as a drink under 12 months, solids from 6 months).
    """
    months = who.age_in_months(dob, dt.date.today())
    labels = content.age_keys()
    reached = [lab for lab in labels if content.age_label_to_months(lab) <= months]
    return reached[-1] if reached else labels[0]


def results_for(child: dict, measurement: dict) -> list[dict]:
    """Every WHO indicator that this measurement can be scored against."""
    measured_on = dt.date.fromisoformat(measurement["measured_on"])
    dob = dt.date.fromisoformat(child["dob"])
    age_months = who.age_in_months(dob, measured_on)
    sex = child["sex"]
    weight = measurement["weight_kg"]
    height = measurement["height_cm"]

    out = []
    for indicator in who.indicators_for(age_months):
        if indicator in ("wfa",) and weight is None:
            continue
        if indicator in ("lhfa", "hfa") and height is None:
            continue
        if indicator in ("bfa", "bmi") and (weight is None or height is None):
            continue

        if indicator == "wfa":
            value, unit = weight, "kg"
        elif indicator in ("lhfa", "hfa"):
            value, unit = height, "cm"
        else:
            value, unit = who.bmi(weight, height), "kg/m²"

        z = who.zscore(indicator, sex, age_months, value)
        out.append(
            {
                "indicator": indicator,
                "label": who.LABELS[indicator],
                "value": value,
                "unit": unit,
                "z": z,
                "percentile": who.percentile_label(z),
                "class": who.classify(indicator, z),
                "source": who.SOURCES[indicator],
            }
        )
    return out


def growth_chart(child: dict, family: str, history: list[dict]) -> alt.LayerChart | None:
    """Chart one family (weight, height, bmi) across the whole age range.

    The curve is built month by month from whichever WHO table covers that
    month, so a history that crosses the 5th birthday keeps every point instead
    of losing the ones on the other side of the switch.
    """
    dob = dt.date.fromisoformat(child["dob"])
    sex = child["sex"]
    lo, hi = (0, 60) if family == "weight" else (0, 228)

    if family == "weight":
        value_of = lambda m: m["weight_kg"]  # noqa: E731
        label, unit = "Weight", "kg"
    elif family == "height":
        value_of = lambda m: m["height_cm"]  # noqa: E731
        label, unit = "Height", "cm"
    else:
        value_of = lambda m: (
            who.bmi(m["weight_kg"], m["height_cm"])
            if m["weight_kg"] and m["height_cm"]
            else None
        )  # noqa: E731
        label, unit = "BMI", "kg/m²"

    points = []
    for m in history:
        value = value_of(m)
        if value is None:
            continue
        age_months = who.age_in_months(dob, dt.date.fromisoformat(m["measured_on"]))
        if age_months < lo or age_months > hi:
            continue
        if who.indicator_at(family, age_months) is None:
            continue
        points.append(
            {
                "month": round(age_months, 1),
                "value": round(value, 2),
                "when": m["measured_on"],
                "age": age_text(dob, dt.date.fromisoformat(m["measured_on"])),
            }
        )

    # Weight-for-age has no table past 60 months, so there is nothing to draw
    # for an older child. Say so rather than showing an empty chart.
    if family == "weight" and not points and history:
        return None

    if points:
        start_month = max(lo, int(min(p["month"] for p in points)) - 6)
        end_month = min(hi, int(max(p["month"] for p in points)) + 6)
    else:
        start_month, end_month = lo, min(hi, lo + 24)

    curve = pd.DataFrame(who.curve_spanning(family, sex, start_month, end_month))
    if curve.empty:
        return None
    long = curve.melt(id_vars="month", var_name="band", value_name="value")
    long["band"] = long["band"].str.upper()

    lines = (
        alt.Chart(long)
        .mark_line(strokeWidth=1.4)
        .encode(
            x=alt.X("month:Q", title="Age (months)"),
            y=alt.Y("value:Q", title=f"{label} ({unit})", scale=alt.Scale(zero=False)),
            color=alt.Color(
                "band:N",
                title="WHO percentile",
                scale=alt.Scale(
                    domain=["P3", "P15", "P50", "P85", "P97"],
                    range=["#c3d3e0", "#93aec6", "#1f4e79", "#93aec6", "#c3d3e0"],
                ),
            ),
        )
    )

    chart = lines
    if points:
        pts = pd.DataFrame(points)
        dots = (
            alt.Chart(pts)
            .mark_circle(size=110, color="#e4572e", opacity=1)
            .encode(
                x="month:Q",
                y="value:Q",
                tooltip=[
                    alt.Tooltip("when:N", title="Measured"),
                    alt.Tooltip("age:N", title="Age"),
                    alt.Tooltip("value:Q", title=f"{label} ({unit})"),
                ],
            )
        )
        chart = lines + dots

    return chart.properties(height=340, width="container")


# --------------------------------------------------------------------------- #
# storage bootstrap
# --------------------------------------------------------------------------- #

@st.cache_resource
def _init_storage() -> str:
    storage.init_db()
    return storage.DB_PATH


DB_PATH = _init_storage()

if "page" not in st.session_state:
    st.session_state.page = "Menu"

child = storage.get_child()

# No profile yet: the only screen is the setup form.
if child is None:
    st.session_state.page = "Profile"


# --------------------------------------------------------------------------- #
# pages
# --------------------------------------------------------------------------- #

if st.session_state.page == "Profile":
    st.title("👶 Welcome to Child Growth Tracker")
    if child is None:
        st.write("Set up one child profile to start. It is saved on the machine that runs this app, so it is still here after a refresh.")
    else:
        st.write("Edit the profile. The measurements you have already saved are kept.")


    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        name = col1.text_input(
            "Child's name",
            value=child["name"] if child else "",
            placeholder="e.g. Youssef",
        )
        sex = col2.radio(
            "Sex at birth (WHO tables are sex-specific)",
            ["Boy", "Girl"],
            index=0 if not child or child["sex"] == "Boy" else 1,
            horizontal=True,
        )
        dob = st.date_input(
            "Date of birth",
            value=dt.date.fromisoformat(child["dob"]) if child else dt.date.today(),
            min_value=dt.date.today() - dt.timedelta(days=19 * 365),
            max_value=dt.date.today(),
            help="Age is calculated from this date, so you never type the age again.",
        )
        saved = st.form_submit_button("Save profile", type="primary")

    if saved:
        if not name.strip():
            st.error("Please enter the child's name.")
        elif len(name.strip()) > 60:
            st.error("That name is too long (60 characters at most).")
        elif dob > dt.date.today():
            st.error("The date of birth cannot be in the future.")
        else:
            storage.save_child(name, dob, sex)
            st.session_state.page = "Menu"
            st.rerun()

    if child is not None:
        st.button("← Back to menu", on_click=go, args=("Menu",))

    st.caption(
        "No login, one profile: anyone with this link can see this child's name, "
        "date of birth and measurements, and can edit or delete them."
    )

elif st.session_state.page == "Menu":
    dob = dt.date.fromisoformat(child["dob"])
    # The name is user input and this heading is raw HTML: escape it so a name
    # containing markup cannot inject anything into the page.
    safe_name = html.escape(child["name"], quote=True)
    st.markdown(
        f"<h1 style='text-align:center;color:#2E7D32;'>👋 {safe_name}</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='text-align:center;color:#4a5a4f;font-size:18px;'>"
        f"{age_text(dob, dt.date.today())} old · {child['sex'].lower()} · "
        f"born {dob.strftime('%d %b %Y')}</p>",
        unsafe_allow_html=True,
    )
    st.write("")

    with st.container(key="menu_grid"):
        row1 = st.columns(2, gap="medium")
        row1[0].button("📊\nGrowth & Vitals", on_click=go, args=("Growth",), key="btn_growth")
        row1[1].button("🏃\nDiet & Activities", on_click=go, args=("Activities",), key="btn_act")
        row2 = st.columns(2, gap="medium")
        row2[0].button("🧠\nDevelopment", on_click=go, args=("Development",), key="btn_dev")
        row2[1].button("💉\nVaccinations", on_click=go, args=("Vaccinations",), key="btn_vax")
        row3 = st.columns(2, gap="medium")
        row3[0].button("👤\nProfile", on_click=go, args=("Profile",), key="btn_prof")

elif st.session_state.page == "Growth":
    dob = dt.date.fromisoformat(child["dob"])
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("📊 Growth & Vitals")
    st.warning(DISCLAIMER, icon="ℹ️")
    st.write("")

    history = storage.measurements(child["id"])

    form_version = st.session_state.get("form_version", 0)
    with st.form(f"measurement_form_{form_version}"):
        st.subheader("Add a measurement")
        c1, c2, c3 = st.columns(3)
        measured_on = c1.date_input(
            "Date measured",
            value=dt.date.today(),
            min_value=dob,
            max_value=dt.date.today(),
        )
        weight = c2.number_input(
            "Weight (kg)",
            min_value=0.0,
            max_value=250.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="e.g. 16.0",
        )
        height = c3.number_input(
            "Height / length (cm)",
            min_value=0.0,
            max_value=220.0,
            value=None,
            step=0.1,
            format="%.1f",
            placeholder="e.g. 103.0",
            help="Measure lying down (length) under 2 years, standing (height) from 2 years.",
        )
        submitted = st.form_submit_button("Save measurement", type="primary")

    if submitted:
        try:
            storage.add_measurement(
                child["id"],
                measured_on,
                None if weight is None else float(weight),
                None if height is None else float(height),
                dob=dob,
            )
        except ValueError as exc:
            # The form keeps what was typed, so a correction is one edit away
            # rather than a full re-entry.
            st.error(str(exc))
        else:
            st.session_state["form_version"] = form_version + 1
            st.rerun()

    if not history:
        st.info("No measurements yet. Add the first one above and the chart fills in.")
    else:
        latest = history[-1]
        latest_date = dt.date.fromisoformat(latest["measured_on"])
        st.subheader(f"Latest measurement · {latest_date.strftime('%d %b %Y')}")
        st.caption(f"Age at measurement: {age_text(dob, latest_date)}")

        cards = results_for(child, latest)
        if not cards:
            st.warning("That measurement is outside the age range the WHO tables cover (0-19 years).")
        else:
            cols = st.columns(len(cards))
            for col, card in zip(cols, cards):
                with col, st.container(border=True):
                    st.markdown(f"**{card['label']}**")
                    st.markdown(
                        f"<div style='font-size:30px;font-weight:700;color:#1f4e79;'>"
                        f"{card['z']:+.2f} z</div>",
                        unsafe_allow_html=True,
                    )
                    st.markdown(f"{card['percentile']} percentile")
                    st.markdown(f"**{card['class']}**")
                    st.caption(f"{card['value']:.2f} {card['unit']}")

            st.caption(who.cutoff_text(cards[0]["indicator"]) + " " + cards[0]["source"] + ".")

        st.divider()
        st.subheader("Growth chart")

        tabs = st.tabs(["Weight", "Height", "BMI"])
        for tab, family in zip(tabs, ["weight", "height", "bmi"]):
            with tab:
                chart = growth_chart(child, family, history)
                if chart is None:
                    st.info(
                        "WHO publishes weight-for-age only up to 5 years. From 5 "
                        "years the BMI tab is the one to read: it is the indicator "
                        "WHO uses for weight in older children."
                    )
                    continue
                st.altair_chart(chart, theme="streamlit")
                st.caption(
                    "Lines are the WHO 3rd, 15th, 50th, 85th and 97th percentiles. "
                    "Height and BMI switch from the WHO 2006 standards to the 2007 "
                    "reference at 5 years, so a score can shift slightly across that "
                    "line even when the child has not changed."
                )

        st.divider()
        st.subheader("History")
        rows = []
        for m in history:
            rows.append(
                {
                    "Date": m["measured_on"],
                    "Age": age_text(dob, dt.date.fromisoformat(m["measured_on"])),
                    "Weight (kg)": m["weight_kg"],
                    "Height (cm)": m["height_cm"],
                }
            )
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")

        with st.expander("Delete a measurement"):
            labels = [
                f"{m['measured_on']} · {m['weight_kg'] if m['weight_kg'] is not None else '–'} kg · "
                f"{m['height_cm'] if m['height_cm'] is not None else '–'} cm"
                for m in history
            ]
            chosen = st.selectbox(
                "Measurement", range(len(labels)), format_func=lambda i: labels[i]
            )
            if st.button("Delete"):
                storage.delete_measurement(history[chosen]["id"])
                st.rerun()

elif st.session_state.page == "Development":
    dob = dt.date.fromisoformat(child["dob"])
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("🧠 Development")

    labels = content.age_keys()
    default_label = nearest_age_label(dob)
    age_selection = st.selectbox(
        "Age", labels, index=labels.index(default_label), key="dev_age"
    )
    entry = development.for_stage(content.AGE_TO_STAGE[age_selection])

    st.caption(
        f"{entry['label']} · what is developing, what helps, and when to ask a "
        f"doctor. These are things most children can do - not a test to pass."
    )

    DOMAINS = [
        ("🏃", "Physical", entry["physical"], "#2E7D32"),
        ("🧩", "Mental", entry["mental"], "#1565C0"),
        ("🤝", "Social", entry["social"], "#AD1457"),
    ]
    for icon, name, text, colour in DOMAINS:
        with st.container(border=True):
            st.markdown(
                f"<div style='font-size:12px;letter-spacing:.08em;color:{colour};"
                f"font-weight:700'>{icon} {name.upper()}</div>",
                unsafe_allow_html=True,
            )
            st.write(text)

    st.subheader("💚 What you can do")
    for tip in entry["support"]:
        st.markdown(f"- {tip}")

    st.subheader("🩺 When to ask a doctor")
    st.info(development.doctor_line(entry))
    st.caption(
        "Not a diagnosis and not a screening test. If something worries you, "
        "say it at the next visit rather than waiting for the next milestone."
    )

elif st.session_state.page == "Activities":
    dob = dt.date.fromisoformat(child["dob"])
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("🏃 Activities, Diet & Milestones")

    labels = content.age_keys()
    default_label = nearest_age_label(dob)
    age_selection = st.selectbox("Age", labels, index=labels.index(default_label))
    stage = content.stage_for_age(age_selection)
    info = content.AGE_INFO[age_selection]

    st.caption(
        f"Age {age_selection} · {stage['label']} · "
        f"{len(stage['activities'])} activities · {len(stage['foods'])} food ideas"
    )

    st.markdown("### 🌟 What to expect")
    st.write(info["experiences"])
    st.divider()

    st.subheader("🎨 Things to do together")
    st.caption(
        "Every activity is tagged by what it builds and by what it costs. "
        "Free means nothing to buy, cheap means about the price of a loaf of bread."
    )

    TYPE_COLOURS = {"physical": "#2E7D32", "mental": "#1565C0", "social": "#AD1457"}
    COST_COLOURS = {"free": "#2E7D32", "cheap": "#EF6C00", "any": "#6A1B9A"}

    def badges(kind: str, cost: str) -> str:
        return (
            f"<span style='background:{TYPE_COLOURS[kind]};color:#fff;padding:2px 8px;"
            f"border-radius:9px;font-size:11px;font-weight:600'>"
            f"{content.TYPE_LABELS[kind][0]}</span> "
            f"<span style='background:{COST_COLOURS[cost]};color:#fff;padding:2px 8px;"
            f"border-radius:9px;font-size:11px;font-weight:600'>"
            f"{content.COST_TAGS[cost][0]}</span>"
        )

    for chunk_start in range(0, len(stage["activities"]), 2):
        row = st.columns(2, gap="medium")
        for col, activity in zip(row, stage["activities"][chunk_start:chunk_start + 2]):
            with col, st.container(border=True):
                img_col, text_col = st.columns([1, 4])
                photo = photo_for(activity["title"], "activity")
                if photo:
                    img_col.image(photo, width=110)
                else:
                    img_col.image(f"assets/icons/{activity['icon']}.png", width=56)
                text_col.markdown(f"#### {activity['title']}")
                text_col.markdown(badges(activity["type"], activity["cost"]), unsafe_allow_html=True)
                parts = steps_of(activity["how"])
                if len(parts) > 1:
                    text_col.markdown("**How to do it**")
                    for i, part in enumerate(parts, 1):
                        text_col.markdown(f"{i}. {part}")
                else:
                    text_col.markdown(f"**How to do it:** {parts[0]}")

    st.divider()

    st.subheader("🍎 Food, and how to make it")
    st.caption(
        "Each item has preparation a parent can follow, a cost tag, and the "
        "infant rules this app already keeps: no juice and no honey under 12 "
        "months, no added salt or sugar for infants, everything cut or mashed "
        "small enough to be safe."
    )

    day = child_day(child, content.AGE_TO_STAGE[age_selection])
    nutrition_panel(child, content.AGE_TO_STAGE[age_selection], day)

    categories = [
        ("breakfast", "🍳 Breakfast"),
        ("main", "🍲 Main meals"),
        ("snack", "🥨 Snacks"),
        ("sweets", "🧁 Sweets"),
        ("drinks", "🧃 Drinks"),
    ]
    tabs = st.tabs([label for _, label in categories])
    for tab, (key, _) in zip(tabs, categories):
        items = [f for f in stage["foods"] if f["category"] == key]
        with tab:
            if not items:
                st.write("Nothing in this group for this age.")
            for food in items:
                with st.container(border=True):
                    img_col, text_col = st.columns([1, 4])
                    photo = photo_for(food["name"])
                    if photo:
                        img_col.image(photo, width=110)
                    else:
                        img_col.image(f"assets/icons/{food['icon']}.png", width=56)
                    text_col.markdown(f"#### {food['name']}")
                    text_col.markdown(
                        f"<span style='background:{COST_COLOURS[food['cost']]};color:#fff;"
                        f"padding:2px 8px;border-radius:9px;font-size:11px;font-weight:600'>"
                        f"{content.COST_TAGS[food['cost']][0]}</span>",
                        unsafe_allow_html=True,
                    )
                    line = nutrition_line(food["name"], day)
                    if line:
                        text_col.markdown(line)
                    parts = steps_of(food["prep"])
                    if len(parts) > 1:
                        text_col.markdown("**How to make it**")
                        for i, part in enumerate(parts, 1):
                            text_col.markdown(f"{i}. {part}")
                    else:
                        text_col.markdown(f"**How to make it:** {parts[0]}")

    st.divider()
    st.subheader("🚧 What is hard at this age - and what helps")
    obstacle = info["challenges"].replace("Obstacle:", "").strip()
    tip = info["tips"].replace("How to overcome:", "").strip()
    with st.container(border=True):
        left, right = st.columns(2, gap="large")
        with left:
            st.markdown(
                "<div style='font-size:12px;letter-spacing:.08em;color:#B23A48;"
                "font-weight:700'>THE CHALLENGE</div>",
                unsafe_allow_html=True,
            )
            st.markdown(f"#### {obstacle}")
        with right:
            st.markdown(
                "<div style='font-size:12px;letter-spacing:.08em;color:#2E7D32;"
                "font-weight:700'>WHAT HELPS</div>",
                unsafe_allow_html=True,
            )
            st.write(tip)

elif st.session_state.page == "Vaccinations":
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("💉 Vaccination schedule & care")
    st.warning(
        "This is not a diagnosis and not medical advice. It is the national "
        "schedule with each vaccine's published information. Always follow your "
        "clinic, and see your paediatrician if anything worries you."
    )
    st.caption(
        "This is the national routine schedule, from birth to school age. Tap a "
        "vaccine to open what it protects against, when it is given, and what to "
        "expect afterwards."
    )

    st.subheader("The schedule")
    for row in vaccines.SCHEDULE:
        with st.container(border=True):
            age_col, given_col = st.columns([1, 2])
            age_col.markdown(f"**{row['age']}**")
            given_col.markdown(row["given"])
            st.caption(row["note"])

    st.caption(vaccines.NOT_COVERED)

    st.divider()
    st.subheader("Each vaccine in detail")
    st.caption("Tap a vaccine to open it: what it protects against, when it is given, what to expect afterwards, and what means go to a doctor.")

    for key, vax in vaccines.panels():
        with st.expander(vax["name"], expanded=(key == "pentavalent")):
            st.markdown(f"**Protects against:** {vax['protects']}")
            st.markdown(f"**When it is given:** {vax['given']}")

            st.markdown("**Common side effects**")
            for item in vax["common"]:
                st.markdown(f"- {item}")

            st.markdown("**Serious side effects**")
            st.markdown(vax["rare"])

            st.markdown("**Aftercare in the first 48 hours**")
            for item in vax["aftercare"]:
                st.markdown(f"- {item}")

    st.caption(
        "Vaccines that are not part of the national schedule are not listed here. "
        "If your doctor recommends one, follow their advice rather than this page."
    )

else:
    # Anything unexpected goes back to the menu rather than rendering a blank page.
    st.session_state.page = "Menu"
    st.rerun()
