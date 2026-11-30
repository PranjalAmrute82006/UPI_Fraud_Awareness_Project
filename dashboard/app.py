
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="UPI Fraud Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PROFESSIONAL CSS DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #071525;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #10243A;
    border-right: 1px solid #24445F;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

.hero-card {
    background: linear-gradient(120deg, #123456, #087E8B);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 25px;
    border: 1px solid #2B7185;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

.hero-kicker {
    color: #A5F3FC;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 2px;
}

.hero-title {
    color: white;
    font-size: 34px;
    font-weight: 800;
    margin-top: 15px;
}

.hero-subtitle {
    color: #DCEFF5;
    font-size: 16px;
    margin-top: 10px;
}

.kpi-card {
    background: #132B43;
    border: 1px solid #294761;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.kpi-label {
    color: #A9BED0;
    font-size: 13px;
    font-weight: 600;
}

.kpi-value {
    color: #FFFFFF;
    font-size: 30px;
    font-weight: 800;
    margin-top: 10px;
}

.kpi-note {
    color: #38D9C5;
    font-size: 12px;
    margin-top: 5px;
}

.section-title {
    color: #F8FAFC;
    font-size: 21px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: #132B43;
    border-left: 4px solid #14B8A6;
    padding: 17px;
    border-radius: 10px;
    margin: 10px 0;
    color: #DCE8F1;
}

div[data-testid="stMetric"] {
    background: #132B43;
    padding: 16px;
    border: 1px solid #294761;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #A9BED0;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

.stTabs [data-baseweb="tab"] {
    color: #CBD5E1;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. PROJECT PATH AND DATA LOADING
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR / "data" / "raw" / "upi_survey_responses.xlsx"
)

@st.cache_data
def load_data():
    return pd.read_excel(DATA_PATH)

try:
    df = load_data()

except FileNotFoundError:
    st.error("Dataset not found. Check data/raw/upi_survey_responses.xlsx")
    st.stop()

# =====================================================
# 4. COLUMN NAMES
# =====================================================

fraud_col = "Q8. In the past 12 months, have you experienced confirmed UPI-related fraud?"

age_col = "Q1. What is your age group?"

occupation_col = "Q2. What is your occupation?"

experience_col = "Q3. How long have you been using UPI?"

app_col = "Q4. Which UPI applications do you use?"

frequency_col = "Q5. How frequently do you use UPI?"

amount_col = "Q6. What is your usual UPI transaction amount?"

awareness_col = "Q13. Do you know that you should never share your UPI PIN or OTP with anyone?"

suspicious_col = "Q12. Have you received suspicious UPI payment requests, messages, calls, or links?"

link_col = "Q14. Have you ever clicked a suspicious payment link or opened a suspicious payment request?"

credential_col = "Q15. Have you ever shared confidential payment credentials with someone who contacted you unexpectedly?"

verify_col = "Q16. How often do you verify the recipient's name and payment amount before authorizing a UPI payment?"

notification_col = "Q17. How often do you check your transaction notifications or bank statements for unfamiliar transactions?"

confidence_col = "Q18. How confident are you in identifying a fake UPI payment request or scam message?"

required_columns = [
    fraud_col, age_col, occupation_col,
    experience_col, app_col, frequency_col,
    amount_col, awareness_col, suspicious_col,
    link_col, credential_col, verify_col,
    notification_col, confidence_col
]

missing_columns = [c for c in required_columns if c not in df.columns]

if missing_columns:
    st.error("Some expected dataset columns are missing:")
    st.write(missing_columns)
    st.stop()


# =====================================================
# 5. DATA HELPERS
# =====================================================

def clean_counts(column):
    return df[column].dropna().astype(str).value_counts()


def chart_layout(fig, height=350):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E2E8F0", size=12),
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1")
        ),
        xaxis=dict(
            gridcolor="#29445D",
            zerolinecolor="#29445D"
        ),
        yaxis=dict(
            gridcolor="#29445D",
            zerolinecolor="#29445D"
        )
    )
    return fig


def make_bar(column, title, horizontal=False):
    data = clean_counts(column).reset_index()
    data.columns = ["Response", "Count"]

    if horizontal:
        fig = px.bar(
            data,
            x="Count",
            y="Response",
            orientation="h",
            text="Count",
            title=title,
            color="Count",
            color_continuous_scale=["#0F766E", "#2DD4BF"]
        )
    else:
        fig = px.bar(
            data,
            x="Response",
            y="Count",
            text="Count",
            title=title,
            color="Count",
            color_continuous_scale=["#0F766E", "#2DD4BF"]
        )

    fig.update_traces(textposition="outside")
    fig.update_coloraxes(showscale=False)

    return chart_layout(fig)


def make_donut(column, title):
    data = clean_counts(column).reset_index()
    data.columns = ["Response", "Count"]

    fig = px.pie(
        data,
        names="Response",
        values="Count",
        hole=0.62,
        title=title,
        color_discrete_sequence=[
            "#14B8A6", "#3B82F6", "#F59E0B",
            "#EF4444", "#A78BFA", "#64748B"
        ]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    return chart_layout(fig)


def kpi_card(label, value, note):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def section(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero-card">
        <div class="hero-kicker">
            🛡️ &nbsp; UPI FRAUD AWARENESS & ANALYTICS
        </div>
        <div class="hero-title">{title}</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# 🛡️ UPI ANALYTICS")
    st.caption("Fraud Awareness & Risk Analysis")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Overview",
            "Survey Analytics",
            "Fraud Awareness",
            "Behavioural Risk",
            "Dataset Explorer"
        ]
    )

    st.divider()

    st.caption("PROJECT INFORMATION")
    st.write("**Project:** UPI Fraud Awareness")
    st.write("**Domain:** Data Science")
    st.write("**Platform:** Streamlit")

    st.divider()
    st.caption("TY B.Sc. Data Science Project")


# =====================================================
# 7. OVERVIEW PAGE
# =====================================================

if page == "Overview":

    hero(
        "UPI Fraud Awareness Dashboard",
        "Interactive survey analytics, behavioural insights and data-driven awareness."
    )

    total = len(df)

    confirmed = int(
        df[fraud_col].astype(str)
        .str.contains("Yes, I experienced confirmed", case=False, na=False)
        .sum()
    )

    suspected = int(
        df[fraud_col].astype(str)
        .str.contains("suspect fraud", case=False, na=False)
        .sum()
    )

    no_fraud = int(
        df[fraud_col].astype(str)
        .str.contains("No, I have not experienced", case=False, na=False)
        .sum()
    )

    awareness_yes = int(
        df[awareness_col].astype(str)
        .str.contains("Yes", case=False, na=False)
        .sum()
    )

    section("Platform Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card("TOTAL RESPONSES", total, "Survey participants")

    with c2:
        kpi_card("CONFIRMED FRAUD", confirmed, "Self-reported cases")

    with c3:
        kpi_card("SUSPECTED FRAUD", suspected, "Unconfirmed cases")

    with c4:
        kpi_card(
            "PIN / OTP AWARENESS",
            f"{awareness_yes}%",
            "Responses containing Yes"
        )

    st.divider()

    section("Fraud Experience & Demographics")

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            make_donut(fraud_col, "Fraud Experience Distribution"),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            make_bar(age_col, "Respondents by Age Group"),
            use_container_width=True
        )

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            make_bar(occupation_col, "Occupation Distribution"),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            make_donut(frequency_col, "UPI Usage Frequency"),
            use_container_width=True
        )

    st.info(
        "The results represent this survey sample only. "
        "They should not be interpreted as national UPI fraud statistics."
    )


# =====================================================
# 8. SURVEY ANALYTICS PAGE
# =====================================================

elif page == "Survey Analytics":

    hero(
        "Survey Analytics",
        "Explore respondent demographics, UPI usage patterns and preferences."
    )

    section("Demographic Insights")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_donut(age_col, "Age Group"),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_bar(occupation_col, "Occupation", horizontal=True),
            use_container_width=True
        )

    section("UPI Usage Patterns")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_bar(frequency_col, "UPI Usage Frequency"),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_donut(amount_col, "Usual Transaction Amount"),
            use_container_width=True
        )

    section("UPI Application Usage")

    st.plotly_chart(
        make_bar(app_col, "UPI Applications Used", horizontal=True),
        use_container_width=True
    )


# =====================================================
# 9. FRAUD AWARENESS PAGE
# =====================================================

elif page == "Fraud Awareness":

    hero(
        "Fraud Awareness Analysis",
        "Understand security awareness and exposure to suspicious UPI activities."
    )

    section("Security Awareness")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_donut(
                awareness_col,
                "UPI PIN and OTP Awareness"
            ),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_donut(
                suspicious_col,
                "Suspicious Messages and Calls"
            ),
            use_container_width=True
        )

    section("Suspicious Activity")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_bar(link_col, "Suspicious Link Behaviour"),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_bar(credential_col, "Confidential Credential Sharing"),
            use_container_width=True
        )

    st.markdown("""
    <div class="info-card">
        <b>Safety Reminder:</b><br>
        Never share your UPI PIN or OTP. Verify the recipient's
        name before authorizing a payment. Do not approve unknown
        collect requests or suspicious links.
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 10. BEHAVIOURAL RISK PAGE
# =====================================================

elif page == "Behavioural Risk":

    hero(
        "Behavioural Risk Analysis",
        "Explore self-reported payment habits and security behaviour."
    )

    st.info(
        "These charts describe survey responses. They do not measure "
        "actual transaction risk or prove that an individual is fraudulent."
    )

    section("Payment Behaviour")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_bar(verify_col, "Recipient Verification Behaviour"),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_bar(notification_col, "Transaction Notification Checking"),
            use_container_width=True
        )

    section("Risk Awareness Behaviour")

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            make_donut(
                confidence_col,
                "Confidence in Identifying Fake Requests"
            ),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            make_donut(
                credential_col,
                "Credential Sharing Behaviour"
            ),
            use_container_width=True
        )

    section("Age Group vs Self-Reported Fraud Experience")

    cross_data = pd.crosstab(
        df[age_col],
        df[fraud_col]
    )

    fig = px.imshow(
        cross_data,
        text_auto=True,
        aspect="auto",
        title="Age Group and Fraud Experience Heatmap",
        color_continuous_scale="Teal"
    )

    st.plotly_chart(
        chart_layout(fig, 450),
        use_container_width=True
    )


# =====================================================
# 11. DATASET EXPLORER PAGE
# =====================================================

elif page == "Dataset Explorer":

    hero(
        "Dataset Explorer",
        "Inspect the survey dataset, missing values and response records."
    )

    section("Dataset Summary")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Total Records", df.shape[0])

    with c2:
        st.metric("Total Columns", df.shape[1])

    with c3:
        st.metric("Missing Cells", int(df.isnull().sum().sum()))

    section("Missing Values Analysis")

    missing = df.isnull().sum()
    missing = missing[missing > 0].sort_values(ascending=False)

    if not missing.empty:

        missing_df = missing.reset_index()
        missing_df.columns = ["Column", "Missing Count"]

        fig = px.bar(
            missing_df,
            x="Missing Count",
            y="Column",
            orientation="h",
            text="Missing Count",
            title="Missing Values by Question",
            color="Missing Count",
            color_continuous_scale="Teal"
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            chart_layout(fig, 450),
            use_container_width=True
        )

    else:
        st.success("No missing values found.")

    section("Survey Records")

    search = st.text_input(
        "Search in dataset",
        placeholder="Enter a keyword..."
    )

    if search:
        filtered = df[
            df.astype(str).apply(
                lambda column: column.str.contains(
                    search, case=False, na=False
                )
            ).any(axis=1)
        ]
    else:
        filtered = df

    st.caption(f"Showing {len(filtered)} records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Survey Data CSV",
        data=csv_data,
        file_name="upi_survey_data.csv",
        mime="text/csv"
    )


# =====================================================
# 12. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#94A3B8;
        padding:15px;
        font-size:13px;
    ">
        🛡️ UPI Fraud Awareness & Behavioural Risk Analytics
        <br>
        TY B.Sc. Data Science | Academic Survey-Based Project
    </div>
    """,
    unsafe_allow_html=True
)
