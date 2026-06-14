import time
import streamlit as st

from utils.loader import load_data
from utils.theme import load_css

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Analyst",
    page_icon="🤖",
    layout="wide"
)

load_css()

alerts, incidents, identities = load_data()

# =====================================================
# HEADER
# =====================================================

st.title("🤖 AI SECURITY ANALYST")
st.caption("Interactive SOC Investigation Assistant")

st.markdown("---")

# =====================================================
# INCIDENT SELECTOR
# =====================================================
# =====================================================
# SEARCH + PRIORITY QUEUE
# =====================================================

severity_rank = {
    "CRITICAL": 0,
    "HIGH": 1,
    "MEDIUM": 2,
    "LOW": 3
}

incident_list = (
    incidents
    .assign(
        severity_rank=lambda df: df["incident_severity"].map(severity_rank)
    )
    .sort_values(
        ["severity_rank", "highest_risk"],
        ascending=[True, False]
    )
)

critical = len(
    incidents[
        incidents["incident_severity"] == "CRITICAL"
    ]
)

high = len(
    incidents[
        incidents["incident_severity"] == "HIGH"
    ]
)

st.info(
    f" AI Investigation Queue • 🔴 {critical} Critical • 🟠 {high} High Priority"
)

# ---------------- Search ----------------

search = st.text_input(
    "🔎 Search Incident ID",
    placeholder="Example: INC-0090"
)

if search:

    incident_list = incident_list[
        incident_list["incident_id"]
        .str.contains(
            search,
            case=False
        )
    ]

# ---------------- Pretty Dropdown ----------------

icons = {
    "CRITICAL": "🔴",
    "HIGH": "🟠",
    "MEDIUM": "🟡",
    "LOW": "🟢"
}

incident_list["display"] = incident_list.apply(
    lambda row:
        f"{icons[row['incident_severity']]} "
        f"{row['incident_id']} | "
        f"{row['assessment']} | "
        f"Risk {row['highest_risk']}",
    axis=1
)

selected = st.selectbox(
    "Select Incident",
    incident_list["display"]
)

selected_incident = selected.split()[1]

incident = incidents[
    incidents["incident_id"] == selected_incident
].iloc[0]



# =====================================================
# SUMMARY
# =====================================================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Threat Level",
    incident["incident_severity"]
)

c2.metric(
    "Risk Score",
    incident["highest_risk"]
)

c3.metric(
    "Assessment",
    incident["assessment"]
)

st.markdown("---")

# =====================================================
# TERMINAL
# =====================================================

st.code(
f"""
root@CyberNexus:~$

Ready.

Type:

analyze {incident['incident_id']}

Press the button below.

root@CyberNexus:~$ █
""",
language="bash"
)

# =====================================================
# ANALYZE BUTTON
# =====================================================

if st.button(" Analyze Incident"):

    progress = st.progress(0)

    terminal = st.empty()

    steps = [

        "Loading telemetry...",

        "Correlating security events...",

        "Evaluating identity behaviour...",

        "Calculating blast radius...",

        "Running AI reasoning engine...",

        "Generating SOC investigation..."
    ]

    text = ""

    for i, step in enumerate(steps):

        text += step + "\n"

        terminal.code(
f"""
root@CyberNexus:~$

{text}

█
""",
language="bash"
        )

        progress.progress(
            int((i+1)/len(steps)*100)
        )

        time.sleep(.55)

    st.success("Analysis Complete")

    st.markdown("---")

    st.subheader("AI Investigation Report")

    if (
        "ai_report" in incident.index
        and
        str(incident["ai_report"]) != "nan"
    ):

        st.markdown(
            incident["ai_report"]
        )

    else:

        st.warning(
            "No AI report available."
        )

    st.markdown("---")

    st.code(
f"""
root@CyberNexus:~$

Threat Confidence......97%

Recommendation.........Escalate

Analyst................AI SOC Engine

Case...................{incident['incident_id']}

Status.................READY

root@CyberNexus:~$ █
""",
language="bash"
    )

    