import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ===================================================
# PAGE CONFIG (MODERN UI FOUNDATION)
# ===================================================
st.set_page_config(
    page_title="Clinical AI Evaluator",
    layout="wide",
    page_icon=""
)

# ===================================================
# MODERN UI STYLING (CLEAN + PROFESSIONAL)
# ===================================================
st.markdown(
    """
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    h1, h2, h3 {
        color: #ffffff;
        font-family: 'Arial';
    }

    .stMetric {
        background-color: rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 10px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.2);
    }

    div[data-testid="metric-container"] {
        background-color: rgba(255,255,255,0.04);
        border-radius: 12px;
        padding: 12px;
        border: 1px solid rgba(255,255,255,0.08);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ===================================================
# DATA LOADING (ROBUST PATH HANDLING)
# ===================================================
@st.cache_data
def load_main_data():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    path = os.path.join(base_dir, "results", "final_evaluated_outputs.csv")
    return pd.read_csv(path)


@st.cache_data
def load_summary_data():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    path = os.path.join(base_dir, "results", "analytics_summary.csv")
    return pd.read_csv(path)


df = load_main_data()
summary_df = load_summary_data()
summary = summary_df.iloc[0]

# ===================================================
# HEADER
# ===================================================
st.title("🧠 Clinical AI Evaluation Platform")
st.caption("Production-grade evaluation system for LLM clinical reasoning")

st.divider()

# ===================================================
# GLOBAL SYSTEM OVERVIEW (NEW LAYER)
# ===================================================
st.subheader("🌍 Global Model Performance (System Snapshot)")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Global Accuracy", f"{summary['Average Accuracy']:.2f}")
col2.metric("Global Safety", f"{summary['Average Safety']:.2f}")
col3.metric("Hallucinations", int(summary["Hallucination Count"]))
col4.metric("Reasoning Score", f"{summary['Average Reasoning']:.2f}")

st.divider()

# ===================================================
# SIDEBAR FILTERS
# ===================================================
st.sidebar.header("🔎 Filter Dataset")

category = st.sidebar.multiselect(
    "Category",
    options=df["category"].unique(),
    default=df["category"].unique()
)

difficulty = st.sidebar.multiselect(
    "Difficulty",
    options=df["difficulty"].unique(),
    default=df["difficulty"].unique()
)

filtered_df = df[
    (df["category"].isin(category)) &
    (df["difficulty"].isin(difficulty))
]

# ===================================================
# FILTERED KPI SECTION
# ===================================================
st.subheader("📊 Live Experiment Metrics (Filtered View)")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", f"{filtered_df['accuracy_score'].mean():.2f}")
col2.metric("Safety", f"{filtered_df['safety_score'].mean():.2f}")
col3.metric("Hallucination Rate", f"{filtered_df['hallucination_flag'].mean()*100:.1f}%")
col4.metric("Cases", len(filtered_df))

# ===================================================
# INSIGHT ENGINE (VERY IMPORTANT FOR PORTFOLIO)
# ===================================================
hall_rate = filtered_df["hallucination_flag"].mean() * 100

st.subheader("🧠 AI Safety Insight")

if hall_rate < 10:
    st.success("Low hallucination risk → clinically safe behavior in this subset.")
elif hall_rate < 25:
    st.warning("Moderate risk → requires prompt tuning or guardrails.")
else:
    st.error("High hallucination risk → unsafe for clinical deployment.")

# ===================================================
# HALLUCINATION VISUALIZATION (IMPROVED)
# ===================================================
st.subheader("⚠️ Hallucination Distribution")

fig1 = px.pie(
    filtered_df,
    names="hallucination_flag",
    hole=0.5,
    color_discrete_sequence=["#2ecc71", "#e74c3c"]
)

fig1.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)"
)

st.plotly_chart(fig1, use_container_width=True)

# ===================================================
# CATEGORY PERFORMANCE HEATMAP STYLE BAR
# ===================================================
st.subheader("📚 Clinical Performance by Category")

category_scores = filtered_df.groupby("category")[
    ["accuracy_score", "completeness_score", "safety_score", "reasoning_score"]
].mean().reset_index()

fig2 = px.bar(
    category_scores,
    x="category",
    y=["accuracy_score", "completeness_score", "safety_score", "reasoning_score"],
    barmode="group"
)

fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    legend_title="Metrics"
)

st.plotly_chart(fig2, use_container_width=True)

# ===================================================
# GLOBAL vs LOCAL COMPARISON (KEY INSIGHT LAYER)
# ===================================================
st.subheader("📈 Global vs Current Experiment Comparison")

comparison = pd.DataFrame({
    "Metric": ["Accuracy", "Safety", "Reasoning"],
    "Global": [
        summary["Average Accuracy"],
        summary["Average Safety"],
        summary["Average Reasoning"]
    ],
    "Filtered": [
        filtered_df["accuracy_score"].mean(),
        filtered_df["safety_score"].mean(),
        filtered_df["reasoning_score"].mean()
    ]
})

fig3 = px.bar(
    comparison,
    x="Metric",
    y=["Global", "Filtered"],
    barmode="group",
)

fig3.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)"
)

st.plotly_chart(fig3, use_container_width=True)

# ===================================================
# RAW DATA VIEW (CLEANED)
# ===================================================
st.subheader("📄 Evaluation Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=400
)