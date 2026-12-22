
import streamlit as st
import pandas as pd
import numpy as np

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="DataTrust AI | Data Quality Intelligence",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #e5e7eb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

[data-testid="stSidebar"] {
    background: #10182b;
    border-right: 1px solid #26324a;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label, span {
    color: #cbd5e1;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #17233b, #111a2e);
    border: 1px solid #293957;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 8px 25px rgba(0,0,0,.15);
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-size: 13px;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #f8fafc !important;
    font-size: 30px;
    font-weight: 800;
}

[data-testid="stMetricDelta"] {
    font-size: 12px;
}

.panel {
    background: linear-gradient(145deg, #17233b, #111a2e);
    border: 1px solid #293957;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 18px;
}

.hero {
    background: linear-gradient(110deg, #172554, #312e81, #1e1b4b);
    border: 1px solid #4338ca;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 32px !important;
    margin-bottom: 5px;
}

.hero p {
    color: #c7d2fe;
    margin-bottom: 0;
}

.section-label {
    color: #818cf8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.status {
    display: inline-block;
    background: #064e3b;
    color: #6ee7b7;
    border: 1px solid #047857;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

.info-card {
    background: #17233b;
    border: 1px solid #293957;
    padding: 16px;
    border-radius: 13px;
    margin-bottom: 10px;
}

.info-title {
    font-size: 13px;
    color: #94a3b8;
}

.info-value {
    font-size: 23px;
    font-weight: 800;
    color: #f8fafc;
    margin-top: 5px;
}

.stButton button, .stDownloadButton button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 10px 18px;
}

.stButton button:hover, .stDownloadButton button:hover {
    border: 1px solid #a5b4fc;
    color: white !important;
}

[data-testid="stFileUploader"] {
    background: #17233b;
    border: 1px dashed #6366f1;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #293957;
    border-radius: 12px;
}

.stProgress > div > div {
    background: linear-gradient(90deg, #6366f1, #a78bfa);
}

hr {
    border-color: #293957;
}

.small-text {
    color: #94a3b8;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DEMO DATA
# --------------------------------------------------
@st.cache_data
def sample_data():
    return pd.DataFrame({
        "customer_id": [1001,1002,1003,1004,1004,1006,1007,1008,1009,1010],
        "age": [24,31,np.nan,45,45,220,29,34,27,41],
        "city": ["Pune","Mumbai","Pune","Delhi","Delhi","Nagpur",None,"Pune","Mumbai","Delhi"],
        "annual_income_inr": [420000,680000,510000,900000,900000,250000,390000,np.nan,610000,720000],
        "orders": [2,5,3,8,8,1,2,4,3,6]
    })


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:

    st.markdown("""
    <div style="padding:8px 0 20px 0;">
        <div style="font-size:25px;font-weight:800;color:#ffffff;">
            🔎 DataTrust <span style="color:#818cf8;">AI</span>
        </div>
        <div style="font-size:11px;color:#94a3b8;">
            DATA QUALITY INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("##### WORKSPACE")

    page = st.radio(
        "Navigation",
        ["Overview", "Data Explorer", "Quality Analysis", "Reports"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("##### DATA SOURCE")

    uploaded = st.file_uploader(
        "Upload CSV / Excel",
        type=["csv", "xlsx", "xls"]
    )

    st.divider()

    st.markdown("##### SYSTEM STATUS")

    st.markdown("""
    <div style="background:#12352d;border:1px solid #166534;
    padding:12px;border-radius:10px;">
        <span style="color:#6ee7b7;font-weight:700;font-size:12px;">
        ● ANALYSIS ENGINE READY
        </span>
        <div style="font-size:11px;color:#a7f3d0;margin-top:5px;">
        Local processing enabled
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")
    st.caption("DataTrust AI · Prototype v1.0")


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
if uploaded is not None:
    try:
        if uploaded.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded)
        else:
            df = pd.read_excel(uploaded)

        data_source = uploaded.name

    except Exception as e:
        st.error(f"Unable to read file: {e}")
        st.stop()

else:
    df = sample_data()
    data_source = "Built-in sample dataset"

if df.empty:
    st.warning("The uploaded dataset is empty.")
    st.stop()


# --------------------------------------------------
# DATA PROFILING
# --------------------------------------------------
rows, cols = df.shape

missing_total = int(df.isna().sum().sum())
duplicate_total = int(df.duplicated().sum())

cells = max(rows * cols, 1)

quality = max(
    0,
    100 * (1 - (missing_total + duplicate_total * cols) / cells)
)

profile = pd.DataFrame({
    "Column": df.columns,
    "Data Type": [str(x) for x in df.dtypes],
    "Missing Values": df.isna().sum().values,
    "Missing %": (df.isna().mean().values * 100).round(1),
    "Unique Values": df.nunique(dropna=True).values,
    "Repeated Values": [
        int(df[c].duplicated().sum()) for c in df.columns
    ]
})


# --------------------------------------------------
# ISSUE DETECTION
# --------------------------------------------------
issues = []

for col in df.columns:

    missing = int(df[col].isna().sum())

    if missing:
        issues.append({
            "Severity": "High" if missing / rows > .2 else "Medium",
            "Issue": "Missing values",
            "Column": col,
            "Count": missing,
            "Recommendation": (
                "Review missing records. Impute only when justified "
                "or retain as unknown."
            )
        })

    repeated = int(df[col].duplicated().sum())

    if repeated:
        issues.append({
            "Severity": "Low",
            "Issue": "Repeated values",
            "Column": col,
            "Count": repeated,
            "Recommendation": (
                "Check whether repeated values are valid before removal."
            )
        })

    if pd.api.types.is_numeric_dtype(df[col]):

        values = pd.to_numeric(
            df[col], errors="coerce"
        ).dropna()

        if len(values) >= 5:

            q1, q3 = values.quantile([.25, .75])
            iqr = q3 - q1

            if iqr > 0:

                mask = (
                    (values < q1 - 1.5 * iqr) |
                    (values > q3 + 1.5 * iqr)
                )

                outliers = int(mask.sum())

                if outliers:
                    issues.append({
                        "Severity": "Medium",
                        "Issue": "Potential numeric outliers",
                        "Column": col,
                        "Count": outliers,
                        "Recommendation": (
                            "Inspect unusual values against business rules."
                        )
                    })

if duplicate_total:
    issues.append({
        "Severity": "High",
        "Issue": "Duplicate rows",
        "Column": "All columns",
        "Count": duplicate_total,
        "Recommendation": (
            "Review exact duplicate records before removing them."
        )
    })

issue_df = pd.DataFrame(
    issues,
    columns=[
        "Severity", "Issue", "Column",
        "Count", "Recommendation"
    ]
)


# --------------------------------------------------
# SUMMARY
# --------------------------------------------------
if issue_df.empty:

    summary = (
        f"The dataset contains {rows} rows and {cols} columns. "
        "No common quality issues were detected by the automated checks."
    )

else:

    top = issue_df.sort_values(
        "Count", ascending=False
    ).head(5)

    details = [
        f"{r['Issue']} in {r['Column']} ({r['Count']} occurrence(s))"
        for _, r in top.iterrows()
    ]

    summary = (
        f"The dataset contains {rows} rows and {cols} columns. "
        f"The automated checks identified {len(issue_df)} issue groups: "
        + "; ".join(details)
        + ". Prioritize high-severity issues and validate findings "
        "before making changes."
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <div class="section-label">INTELLIGENT DATA AUDITING PLATFORM</div>
    <h1>Data Quality Command Center</h1>
    <p>Discover data inconsistencies, identify anomalies and improve
    dataset reliability with automated profiling.</p>
</div>
""", unsafe_allow_html=True)

header_l, header_r = st.columns([4, 1])

with header_l:
    st.markdown(f"### {page}")
    st.caption(f"Source: {data_source}")

with header_r:
    st.markdown(
        '<div style="text-align:right;padding-top:10px;">'
        '<span class="status">● ENGINE ACTIVE</span></div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------
if page == "Overview":

    st.markdown("### Dataset health overview")

    a, b, c, d = st.columns(4)

    a.metric("TOTAL ROWS", f"{rows:,}")
    b.metric("TOTAL COLUMNS", f"{cols:,}")
    c.metric("MISSING CELLS", f"{missing_total:,}")
    d.metric("QUALITY SCORE", f"{quality:.1f}/100")

    st.markdown("")

    left, right = st.columns([1.4, 1], gap="large")

    with left:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        st.markdown("### Dataset preview")
        st.caption("First 10 records from the selected dataset")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with right:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        st.markdown("### Overall dataset health")

        st.markdown(
            f'<div style="font-size:46px;font-weight:800;color:#a5b4fc;">'
            f'{quality:.1f}<span style="font-size:18px;color:#94a3b8;">/100</span></div>',
            unsafe_allow_html=True
        )

        st.progress(int(quality))

        st.caption("Indicative score based on missing cells and exact duplicate rows.")

        st.divider()

        st.markdown(f"**Missing cells:** {missing_total:,}")
        st.markdown(f"**Duplicate rows:** {duplicate_total:,}")
        st.markdown(f"**Detected issue groups:** {len(issue_df):,}")

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### Quick insights")

    x, y, z = st.columns(3)

    with x:
        st.markdown(
            f'<div class="info-card"><div class="info-title">'
            f'MISSING DATA</div><div class="info-value">{missing_total}</div>'
            f'<div class="small-text">Cells requiring attention</div></div>',
            unsafe_allow_html=True
        )

    with y:
        st.markdown(
            f'<div class="info-card"><div class="info-title">'
            f'DUPLICATE RECORDS</div><div class="info-value">{duplicate_total}</div>'
            f'<div class="small-text">Exact repeated rows</div></div>',
            unsafe_allow_html=True
        )

    with z:
        st.markdown(
            f'<div class="info-card"><div class="info-title">'
            f'ISSUE GROUPS</div><div class="info-value">{len(issue_df)}</div>'
            f'<div class="small-text">Automated findings</div></div>',
            unsafe_allow_html=True
        )


# --------------------------------------------------
# DATA EXPLORER
# --------------------------------------------------
elif page == "Data Explorer":

    st.markdown("### Explore your dataset")
    st.caption("Search, inspect and understand the uploaded data.")

    search = st.text_input(
        "Search across the dataset",
        placeholder="Enter a value to search..."
    )

    view = df.copy()

    if search.strip():

        mask = view.astype(str).apply(
            lambda col: col.str.contains(
                search, case=False, na=False
            )
        ).any(axis=1)

        view = view[mask]

    st.markdown(f"**{len(view):,} matching records**")

    st.dataframe(
        view,
        use_container_width=True,
        hide_index=True,
        height=500
    )

    st.markdown("### Column-level quality profile")

    st.dataframe(
        profile,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# QUALITY ANALYSIS
# --------------------------------------------------
elif page == "Quality Analysis":

    st.markdown("### Quality diagnostics")
    st.caption("Automated checks for missing values, repeated values and outliers.")

    a, b, c = st.columns(3)

    a.metric("Missing cells", missing_total)
    b.metric("Duplicate rows", duplicate_total)
    c.metric("Issue groups", len(issue_df))

    st.markdown("### Missing values by column")

    missing_chart = df.isna().sum()

    if missing_chart.sum() > 0:
        st.bar_chart(missing_chart)
    else:
        st.success("No missing values detected.")

    st.markdown("### Column-level profile")

    st.dataframe(
        profile,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Detected issues and recommended actions")

    if issue_df.empty:
        st.success("No common quality issues detected.")

    else:

        st.dataframe(
            issue_df,
            use_container_width=True,
            hide_index=True,
            height=400
        )

        st.caption(
            "Severity is a triage indicator. Review each finding "
            "against your business rules."
        )


# --------------------------------------------------
# REPORTS PAGE
# --------------------------------------------------
elif page == "Reports":

    st.markdown("### Data quality audit report")

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown("#### Automated quality summary")
    st.write(summary)

    st.divider()

    st.markdown("#### Audit statistics")

    a, b, c = st.columns(3)

    a.metric("Rows analyzed", f"{rows:,}")
    b.metric("Columns analyzed", f"{cols:,}")
    c.metric("Quality score", f"{quality:.1f}/100")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### Export your results")

    clean = df.drop_duplicates().copy()

    st.caption(
        f"Exact duplicate removal preview: {rows:,} rows before, "
        f"{len(clean):,} rows after."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "⬇ Download Quality Audit Report",
            issue_df.to_csv(index=False).encode("utf-8"),
            file_name="datatrust_quality_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:

        st.download_button(
            "⬇ Download Reviewed Dataset",
            clean.to_csv(index=False).encode("utf-8"),
            file_name="datatrust_reviewed_dataset.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.info(
        "The reviewed dataset removes exact duplicate rows only. "
        "Missing values and outliers are not automatically changed."
    )

    with st.expander("About the analysis engine and limitations"):

        st.write(
            "DataTrust AI uses transparent Python and Pandas profiling "
            "rules to identify common data quality issues. Numeric "
            "outliers are detected using the Interquartile Range (IQR) "
            "method. The quality score is an indicative prototype metric, "
            "not an industry-standard certification. The generated "
            "summary is rule-based and does not use an external LLM. "
            "All processing happens locally in this application."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()

st.markdown("""
<div style="text-align:center;padding:10px;">
    <div style="font-size:13px;font-weight:700;color:#a5b4fc;">
        🔎 DATATRUST AI
    </div>
    <div style="font-size:11px;color:#64748b;margin-top:5px;">
        Automated Data Quality Intelligence · Educational Prototype
    </div>
</div>
""", unsafe_allow_html=True)
