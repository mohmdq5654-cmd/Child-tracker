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

import altair as alt
import pandas as pd
import streamlit as st

import content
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
    months = who.age_in_months(dob, on)
    years = int(months // 12)
    rest = int(round(months - years * 12))
    if rest == 12:
        years += 1
        rest = 0
    if years == 0:
        return f"{rest} month{'s' if rest != 1 else ''}"
    if rest == 0:
        return f"{years} year{'s' if years != 1 else ''}"
    return f"{years} year{'s' if years != 1 else ''} {rest} month{'s' if rest != 1 else ''}"


def go(page: str) -> None:
    st.session_state.page = page


def nearest_age_label(dob: dt.date) -> str:
    """Pick the closest entry on the Activities screen to the child's age."""
    months = who.age_in_months(dob, dt.date.today())
    labels = content.age_keys()
    return min(labels, key=lambda lab: abs(content.age_label_to_months(lab) - months))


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


def growth_chart(child: dict, indicator: str, history: list[dict]) -> alt.LayerChart | None:
    dob = dt.date.fromisoformat(child["dob"])
    sex = child["sex"]
    lo, hi = who.RANGES[indicator]

    if indicator == "wfa":
        value_of = lambda m: m["weight_kg"]  # noqa: E731
        label, unit = "Weight", "kg"
    elif indicator in ("lhfa", "hfa"):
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
        points.append(
            {
                "month": round(age_months, 1),
                "value": round(value, 2),
                "when": m["measured_on"],
                "age": age_text(dob, dt.date.fromisoformat(m["measured_on"])),
            }
        )

    if points:
        start = max(lo, int(min(p["month"] for p in points)) - 6)
        end = min(hi, int(max(p["month"] for p in points)) + 6)
    else:
        start, end = lo, min(hi, lo + 24)

    curve = pd.DataFrame(who.curve(indicator, sex, start, end))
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
        st.write("Set up one child profile to start. It is saved on this device, so it is still here after a refresh.")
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
            min_value=dt.date(1990, 1, 1),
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
        row2[0].button("💉\nVaccinations", on_click=go, args=("Vaccinations",), key="btn_vax")
        row2[1].button("👤\nProfile", on_click=go, args=("Profile",), key="btn_prof")

elif st.session_state.page == "Growth":
    dob = dt.date.fromisoformat(child["dob"])
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("📊 Growth & Vitals")
    st.warning(DISCLAIMER, icon="ℹ️")
    st.write("")

    history = storage.measurements(child["id"])

    with st.form("measurement_form", clear_on_submit=True):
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
        if not weight and not height:
            st.error("Enter a weight, a height, or both.")
        elif measured_on < dob:
            st.error("That date is before the child was born.")
        else:
            storage.add_measurement(
                child["id"],
                measured_on,
                float(weight) if weight else None,
                float(height) if height else None,
            )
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

            st.caption(
                "WHO cut-offs: height-for-age below -2 z is stunting; BMI-for-age "
                "above +2 z is overweight, above +3 z is obese; weight-for-age below "
                "-2 z is underweight. " + cards[0]["source"] + "."
            )

        st.divider()
        st.subheader("Growth chart")

        tabs = st.tabs(["Weight", "Height", "BMI"])
        chart_specs = [
            ("Weight", "wfa"),
            ("Height", "lhfa" if who.age_in_months(dob, latest_date) <= 60 else "hfa"),
            ("BMI", "bfa" if who.age_in_months(dob, latest_date) <= 60 else "bmi"),
        ]
        for tab, (name, indicator) in zip(tabs, chart_specs):
            with tab:
                chart = growth_chart(child, indicator, history)
                st.altair_chart(chart, theme="streamlit")
                st.caption(f"{who.SOURCES[indicator]}. Lines are the WHO 3rd, 15th, 50th, 85th and 97th percentiles.")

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
            labels = {
                f"{m['measured_on']} · {m['weight_kg'] or '–'} kg · {m['height_cm'] or '–'} cm": m["id"]
                for m in history
            }
            chosen = st.selectbox("Measurement", list(labels))
            if st.button("Delete"):
                storage.delete_measurement(labels[chosen])
                st.rerun()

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
                img_col.image(f"assets/icons/{activity['icon']}.png", width=52)
                text_col.markdown(f"**{activity['title']}**")
                text_col.markdown(badges(activity["type"], activity["cost"]), unsafe_allow_html=True)
                st.write(activity["how"])

    st.divider()

    st.subheader("🍎 Food, and how to make it")
    st.caption(
        "Each item has preparation a parent can follow, a cost tag, and the "
        "infant rules this app already keeps: no juice and no honey under 12 "
        "months, no added salt or sugar for infants, everything cut or mashed "
        "small enough to be safe."
    )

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
                    img_col, text_col = st.columns([1, 5])
                    img_col.image(f"assets/icons/{food['icon']}.png", width=48)
                    text_col.markdown(f"**{food['name']}**")
                    text_col.markdown(
                        f"<span style='background:{COST_COLOURS[food['cost']]};color:#fff;"
                        f"padding:2px 8px;border-radius:9px;font-size:11px;font-weight:600'>"
                        f"{content.COST_TAGS[food['cost']][0]}</span>",
                        unsafe_allow_html=True,
                    )
                    st.write(f"**How to make it:** {food['prep']}")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🚧 Obstacles & challenges")
        st.error(info["challenges"])
    with col2:
        st.subheader("🛠️ How to overcome them")
        st.success(info["tips"])

elif st.session_state.page == "Vaccinations":
    st.button("← Back to menu", on_click=go, args=("Menu",))
    st.title("💉 Vaccination schedule & care")
    st.warning(
        "This is not a diagnosis and not medical advice. It is the national "
        "schedule with each vaccine's published information. Always follow your "
        "clinic, and see your paediatrician if anything worries you."
    )
    st.caption(
        "Schedule: Egypt's national childhood immunisation schedule, published by "
        "UNICEF Egypt for the Ministry of Health and Population. Side effects and "
        "aftercare: the NHS page for each vaccine, with its review date, listed "
        "under each vaccine below."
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

            st.markdown("**Sources for this vaccine**")
            for title, url, reviewed in vax["sources"]:
                st.markdown(f"- [{title}]({url}) - {reviewed}")

    st.divider()
    st.subheader("Sources")
    for src in vaccines.SCHEDULE_SOURCES:
        st.markdown(f"- [{src['title']}]({src['url']}) - {src['detail']}")
    st.caption(
        "Vaccines that are not part of the national schedule are not listed here. "
        "If your doctor recommends one, follow their advice rather than this page."
    )
