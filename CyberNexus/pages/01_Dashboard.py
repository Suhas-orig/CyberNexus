import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="CyberNexus",
    page_icon="🚨",
    layout="wide"
)

# =====================================================
# CSS
# =====================================================

def load_css():

    with open("assets/styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# =====================================================
# LOAD DATA
# =====================================================

alerts = pd.read_csv("data/alerts.csv")
incidents = pd.read_csv("data/incidents.csv")
identities = pd.read_csv("data/identities.csv")

# =====================================================
# HEADER
# =====================================================

st.markdown("""
# CYBERNEXUS TERMINAL

`IDENTITY THREAT DETECTION & INCIDENT INTELLIGENCE PLATFORM`

---
""")

# =====================================================
# SYSTEM STATUS
# =====================================================

st.markdown("### SYSTEM STATUS")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    #### ALERTS

    # `{len(alerts)}`
    """)

with col2:
    st.markdown(f"""
    #### INCIDENTS

    # `{len(incidents)}`
    """)

with col3:
    critical_count = len(
        incidents[
            incidents["incident_severity"] == "CRITICAL"
        ]
    )

    st.markdown(f"""
    #### CRITICAL

    # `{critical_count}`
    """)

with col4:

    high_risk_ids = len(
        identities[
            identities["identity_severity"].isin(
                ["HIGH", "CRITICAL"]
            )
        ]
    )

    st.markdown(f"""
    #### HIGH-RISK IDS

    # `{high_risk_ids}`
    """)

# =====================================================
# CHARTS
# =====================================================

# =====================================================
# CYBER ANALYTICS
# =====================================================

st.markdown("---")
st.subheader("📊 CYBER ANALYTICS")

left, right = st.columns(2)

# -----------------------------
# INCIDENT SEVERITY
# -----------------------------

severity_counts = (
    incidents["incident_severity"]
    .value_counts()
    .reset_index()
)

severity_counts.columns = [
    "Severity",
    "Count"
]

severity_order = [
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL"
]

severity_colors = {
    "LOW": "#00ff88",
    "MEDIUM": "#ffe066",
    "HIGH": "#ff8c42",
    "CRITICAL": "#ff3b30"
}

fig1 = px.pie(
    severity_counts,
    values="Count",
    names="Severity",
    hole=.65,
    color="Severity",
    color_discrete_map=severity_colors,
    category_orders={
        "Severity": severity_order
    }
)

fig1.update_layout(
    title="Incident Severity Distribution",
    paper_bgcolor="#050505",
    plot_bgcolor="#050505",
    font_color="#00ff88",
    showlegend=True
)

with left:
    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# -----------------------------
# THREAT ASSESSMENTS
# -----------------------------

assessment_counts = (
    incidents["assessment"]
    .value_counts()
    .reset_index()
)

assessment_counts.columns = [
    "Assessment",
    "Count"
]

fig2 = px.bar(
    assessment_counts,
    x="Count",
    y="Assessment",
    orientation="h",
    color="Count",
    color_continuous_scale="Greens"
)

fig2.update_layout(
    title="Threat Assessments",
    paper_bgcolor="#050505",
    plot_bgcolor="#050505",
    font_color="#00ff88",
    coloraxis_showscale=False
)

with right:
    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.markdown("---")

left, right = st.columns(2)

identity_counts = (
    identities["identity_severity"]
    .value_counts()
    .reset_index()
)

identity_counts.columns = [
    "Severity",
    "Count"
]

fig3 = px.pie(
    identity_counts,
    values="Count",
    names="Severity",
    hole=.6,
    color="Severity",
    color_discrete_map=severity_colors
)

fig3.update_layout(
    title="Identity Risk Distribution",
    paper_bgcolor="#050505",
    plot_bgcolor="#050505",
    font_color="#00ff88"
)

with left:
    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    dept = (
    identities
    .groupby("department")
    .identity_risk_score
    .mean()
    .reset_index()
)

fig4 = px.bar(
    dept,
    x="department",
    y="identity_risk_score",
    color="identity_risk_score",
    color_continuous_scale="Greens"
)

fig4.update_layout(
    title="Average Identity Risk by Department",
    paper_bgcolor="#050505",
    plot_bgcolor="#050505",
    font_color="#00ff88",
    coloraxis_showscale=False
)

with right:
    st.plotly_chart(
        fig4,
        use_container_width=True
    )
# =====================================================
# TOP INCIDENTS
# =====================================================

st.markdown("---")

st.subheader("ACTIVE INCIDENT QUEUE")

display_cols = [
    "incident_id",
    "user_id",
    "assessment",
    "incident_severity",
    "highest_risk",
    "blast_radius"
]

st.dataframe(
    incidents[
        display_cols
    ]
    .sort_values(
        "highest_risk",
        ascending=False
    )
    .head(10),
    use_container_width=True
)

# =====================================================
# CRITICAL INCIDENTS
# =====================================================

st.markdown("---")

st.subheader("CRITICAL INCIDENT WATCHLIST")

critical_view = incidents[
    incidents["incident_severity"] == "CRITICAL"
][
    [
        "incident_id",
        "user_id",
        "assessment",
        "highest_risk",
        "blast_radius"
    ]
]

st.dataframe(
    critical_view,
    use_container_width=True
)

# =====================================================
# TERMINAL FOOTER
# =====================================================

st.markdown("---")
st.markdown("---")

st.subheader("📡 LIVE THREAT FEED")

feed = incidents.sort_values(
    "highest_risk",
    ascending=False
).head(5)

for _, row in feed.iterrows():

    st.markdown(
        f"""
🔴 **{row['incident_id']}**

{row['assessment']}

Risk Score: **{row['highest_risk']}**

---
"""
    )
st.code(
"""

root@soc:~$ system_status

threat_engine........ONLINE
identity_engine......ONLINE
incident_engine......ONLINE
ai_analyst...........ONLINE

monitoring...........ACTIVE

root@soc:~$
""",
language="bash"
)