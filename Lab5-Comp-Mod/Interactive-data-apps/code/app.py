# Interactive Essay Topic Analysis Dashboard (HBF seminar 2025-01-28)
# Dataset: Vaidis et al. (2024), CC BY-NC 4.0 — https://osf.io/mgjh8/
# Updated: 2026-12-08 (2027 edition)
#
# Run locally from the repository root:
#   uv run streamlit run Lab5-Comp-Mod/Interactive-data-apps/code/app.py

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent
DATA_PATH = DATA_DIR / "prepared-data.csv"
NOT_REPORTED = "(Not reported)"

# Set page config
st.set_page_config(page_title="Essay Topic Analysis", layout="wide")


def ci95_half_width(series: pd.Series) -> float:
    """Two-sided 95% confidence interval half-width using non-NaN count and Student's t."""
    n = int(series.count())
    if n < 2:
        return np.nan
    se = series.std(ddof=1) / np.sqrt(n)
    return float(stats.t.ppf(0.975, df=n - 1) * se)


@st.cache_data
def load_data(csv_path: Path) -> pd.DataFrame:
    """Load and clean the Vaidis et al. (2024) pretest CSV."""
    df = pd.read_csv(csv_path, low_memory=False)
    df["start_date"] = pd.to_datetime(df["start_date"], errors="coerce")
    df["end_date"] = pd.to_datetime(df["end_date"], errors="coerce")
    # Fill missing categorical labels with an explicit string so equality filters work
    df["gender"] = df["gender"].fillna(NOT_REPORTED).astype(str)
    df["university"] = df["university"].fillna(NOT_REPORTED).astype(str)
    df["university_short"] = df["university_short"].fillna(NOT_REPORTED).astype(str)
    return df


# Gracefully handle missing git-ignored CSV
if not DATA_PATH.exists():
    st.title("Essay Topic Analysis")
    st.error(
        f"Dataset not found at `{DATA_PATH.name}` inside `{DATA_DIR}`.\n\n"
        "`prepared-data.csv` (~19.4 MB, CC BY-NC 4.0 — Vaidis et al., 2024) is "
        "git-ignored. Download it from https://osf.io/mgjh8/ and save it to "
        "`Lab5-Comp-Mod/Interactive-data-apps/code/prepared-data.csv`, then rerun this app."
    )
    st.stop()

try:
    data = load_data(DATA_PATH)
except Exception as exc:
    st.error(f"Error loading data: {exc}")
    st.stop()

# Sidebar filters
st.sidebar.title("Filters")

topic_options = list(data["item_short"].dropna().unique())
selected_topic = st.sidebar.selectbox(
    "Select Topic:",
    options=topic_options,
    index=0,
)

uni_options = ["all"] + sorted(data["university"].unique())
selected_university = st.sidebar.selectbox(
    "Select University:",
    options=uni_options,
    index=0,
)

gender_options = ["all"] + sorted(data["gender"].unique())
selected_gender = st.sidebar.selectbox(
    "Select Gender:",
    options=gender_options,
    index=0,
)

# Age range slider + explicit checkbox so participants with missing age (NA) are NOT silently dropped
valid_ages = data["age"].dropna()
age_min = int(valid_ages.min())
age_max = int(valid_ages.max())
selected_age_range = st.sidebar.slider(
    "Age Range:",
    min_value=age_min,
    max_value=age_max,
    value=(age_min, age_max),
)
n_missing_age_ids = int(data.loc[data["age"].isna(), "ID"].nunique())
include_missing_age = st.sidebar.checkbox(
    f"Include missing age (NA) [{n_missing_age_ids} participants]",
    value=True,
)

# Filter data based on selections
filtered_data = data[data["item_short"] == selected_topic]

if selected_university != "all":
    filtered_data = filtered_data[filtered_data["university"] == selected_university]
if selected_gender != "all":
    filtered_data = filtered_data[filtered_data["gender"] == selected_gender]

age_in_range = (
    (filtered_data["age"] >= selected_age_range[0])
    & (filtered_data["age"] <= selected_age_range[1])
)
if include_missing_age:
    filtered_data = filtered_data[age_in_range | filtered_data["age"].isna()]
else:
    filtered_data = filtered_data[age_in_range]

# Create main layout
st.title("Essay Topic Analysis")
st.caption(
    "Vaidis et al. (2024) cognitive dissonance replication pretest "
    "(CC BY-NC 4.0, https://osf.io/mgjh8/)"
)

# Display sample size (both total unique participants and non-missing attitude ratings)
n_participants = int(filtered_data["ID"].nunique())
n_non_na_att = int(filtered_data["attitude"].count())
st.write(
    f"Sample size: **{n_participants}** participants "
    f"({n_non_na_att} non-missing attitude ratings)"
)

if filtered_data.empty:
    st.warning("No observations match the selected filter combination.")
else:
    # Create 2x2 grid of plots
    col1, col2 = st.columns(2)

    with col1:
        fig_attitude = px.histogram(
            filtered_data,
            x="attitude",
            nbins=9,
            title="Attitude Distribution",
        )
        fig_attitude.update_xaxes(tickvals=list(range(1, 10)))
        st.plotly_chart(fig_attitude, width="stretch")

        side_counts = filtered_data["side"].value_counts(normalize=True)
        fig_side = px.bar(
            x=side_counts.index,
            y=side_counts.values,
            title="Side Distribution",
            labels={"x": "Side", "y": "Proportion"},
        )
        fig_side.update_traces(
            text=[f"{v:.1%}" for v in side_counts.values],
            textposition="outside",
        )
        st.plotly_chart(fig_side, width="stretch")

    with col2:
        fig_importance = px.histogram(
            filtered_data,
            x="importance",
            nbins=9,
            title="Importance Distribution",
        )
        fig_importance.update_xaxes(tickvals=list(range(1, 10)))
        st.plotly_chart(fig_importance, width="stretch")

        plaus_counts = filtered_data["plausibility"].value_counts(normalize=True)
        fig_plaus = px.bar(
            x=plaus_counts.index,
            y=plaus_counts.values,
            title="Plausibility Distribution",
            labels={"x": "Plausibility", "y": "Proportion"},
        )
        fig_plaus.update_traces(
            text=[f"{v:.1%}" for v in plaus_counts.values],
            textposition="outside",
        )
        st.plotly_chart(fig_plaus, width="stretch")

# Compare Labs section
st.markdown("---")
st.header("Compare Labs")

ctrl_col, info_col = st.columns([1, 2])

with ctrl_col:
    compare_topic = st.selectbox(
        "Select Topic for Comparison:",
        options=topic_options,
        key="compare_topic",
    )
    measure = st.selectbox(
        "Measure of Center:",
        options=["mean", "median"],
        key="measure",
    )
    variance = st.selectbox(
        "Measure of Variance:",
        options=["none", "standard deviation", "95% CI"],
        key="variance",
    )

with info_col:
    if measure == "median" and variance != "none":
        st.info("SD and Student-t 95% CI error bars apply to the mean and are hidden for the median.")

# Calculate per-lab statistics using non-NaN counts
lab_data = data[data["item_short"] == compare_topic].groupby("university_short")
lab_n = lab_data["attitude"].count()

if measure == "mean":
    center = lab_data["attitude"].mean()
    if variance == "standard deviation":
        error = lab_data["attitude"].std(ddof=1)
    elif variance == "95% CI":
        error = lab_data["attitude"].agg(ci95_half_width)
    else:
        error = None
else:
    center = lab_data["attitude"].median()
    error = None

# Create discrete per-bar error_y lab comparison plot (never a continuous ribbon across categories!)
fig_labs = go.Figure()
bar_kwargs = {
    "x": center.index,
    "y": center.values,
    "name": f"{measure}" + (f" (± {variance})" if error is not None else ""),
    "customdata": lab_n.reindex(center.index).values,
    "hovertemplate": (
        "University: %{x}<br>"
        f"{measure.capitalize()}: %{{y:.2f}}<br>"
        "Non-missing n: %{customdata}<extra></extra>"
    ),
}
if error is not None:
    bar_kwargs["error_y"] = {
        "type": "data",
        "array": error.values,
        "visible": True,
    }

fig_labs.add_trace(go.Bar(**bar_kwargs))

fig_labs.update_layout(
    title=f"Attitude by University ({measure}"
    + (f", ± {variance}" if error is not None else "")
    + ")",
    xaxis_title="University",
    yaxis_title="Attitude (1–9 scale)",
    yaxis_range=[1, 9],
    yaxis_tickvals=list(range(1, 10)),
)

st.plotly_chart(fig_labs, width="stretch")

# Display university codes and names
st.markdown("### University Codes")
uni_codes = (
    data[["university_short", "university"]]
    .drop_duplicates()
    .sort_values("university_short")
)
st.dataframe(
    uni_codes.rename(columns={"university_short": "Code", "university": "University"}),
    width="stretch",
)
