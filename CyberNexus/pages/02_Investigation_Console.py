import ast
import streamlit as st

from utils.loader import load_data
from utils.theme import load_css

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Investigation Console",
    layout="wide"
)

load_css()

alerts, incidents, identities = load_data()

# ==========================================================
# HEADER
# ==========================================================

st.title("INVESTIGATION CONSOLE")
st.caption("SOC Case Management & Threat Investigation")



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

# ---------- Search ----------

search = st.text_input(
    "Search Incident ID",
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


icons = {
    "CRITICAL": "🔴",
    "HIGH": "🟠",
    "MEDIUM": "🟡",
    "LOW": "🟢"
}

incident_list["display"] = incident_list.apply(

    lambda row:
        f"{icons[row['incident_severity']]}  "
        f"{row['incident_id']}  |  "
        f"{row['assessment']}  |  "
        f"Risk {row['highest_risk']}",

    axis=1
)

selected = st.selectbox(
    "Select Investigation Case",
    incident_list["display"]
)

selected_incident = selected.split()[1]

incident = incidents[
    incidents["incident_id"] == selected_incident
].iloc[0]

# ==========================================================
# REPORT SOURCE
# ==========================================================

report = str(incident.get("ai_report", "")).strip()

is_fallback = report.startswith("# Incident Analysis:")

is_gemini = not is_fallback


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
    f"🔴 {critical} Critical  |  🟠 {high} High Priority cases available for investigation."
)
# ==========================================================
# CASE HEADER
# ==========================================================

st.markdown("---")

severity = incident["incident_severity"]

if severity == "CRITICAL":
    badge = "🔴 CRITICAL"

elif severity == "HIGH":
    badge = "🟠 HIGH"

elif severity == "MEDIUM":
    badge = "🟡 MEDIUM"

else:
    badge = "🟢 LOW"

st.markdown(f"""
### CASE FILE

**Case ID:** `{incident["incident_id"]}`

**Assessment:** {incident["assessment"]}

**Status:** {badge}
""")

# ==========================================================
# METRICS
# ==========================================================

st.markdown("---")

m1, m2, m3, m4 = st.columns(4)

m1.metric(
    "Risk Score",
    incident["highest_risk"]
)

m2.metric(
    "Blast Radius",
    incident["blast_radius"]
)

m3.metric(
    "Critical Systems",
    incident["critical_system_count"]
)

m4.metric(
    "Suspicious Events",
    incident["total_events"]
)

# ==========================================================
# IDENTITY PROFILE
# ==========================================================

st.markdown("---")

left, right = st.columns(2)

with left:

    st.subheader("Identity Profile")

    st.markdown(f"""
**User ID**

{incident["user_id"]}

---

**Department**

{incident["department"]}

---

**Privilege**

{incident["privilege_level"]}
""")

with right:

    st.subheader("Threat Overview")

    st.markdown(f"""
**Assessment**

{incident["assessment"]}

---

**Severity**

{incident["incident_severity"]}

---

**Risk Score**

{incident["highest_risk"]}
""")

# ==========================================================
# RESOURCES / ACTIONS
# ==========================================================

st.markdown("---")

left, right = st.columns(2)

def parse_list(value):

    try:

        if isinstance(value, str):
            return ast.literal_eval(value)

        return value

    except:
        return [value]

resources = parse_list(incident["resource"])
actions = parse_list(incident["action"])

with left:

    st.subheader("🗄 Observed Resources")

    for item in resources:
        st.markdown(f"▪ {item}")

with right:

    st.subheader("⚙ Observed Actions")

    for item in actions:
        st.markdown(f"✓ {item}")

# ==========================================================
# INCIDENT NARRATIVE
# ==========================================================

st.markdown("---")

st.subheader("Incident Narrative")

st.info(
    incident["incident_narrative"]
)

# ==========================================================
# INVESTIGATION REPORT
# ==========================================================

st.markdown("---")

if is_gemini:

    st.subheader("AI Investigation Report")
    st.caption("Generated using Gemini AI")

else:

    st.subheader("⚙ Automated Investigation Report")
    st.caption("Generated by the CyberNexus Risk Engine")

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
        "No investigation report is available."
    )

# ==========================================================
# TERMINAL
# ==========================================================

engine = (
    "Gemini AI"
    if is_gemini
    else "CyberNexus Risk Engine"
)

st.markdown("---")

st.code(f"""
root@CyberNexus:~$

Investigation Status.....COMPLETE

Case.....................{incident["incident_id"]}

Threat Level.............{incident["incident_severity"]}

Risk Score...............{incident["highest_risk"]}

Recommendation...........Escalate for Analyst Review

Analysis Engine..........{engine}

Report Type..............{"AI Generated" if is_gemini else "Automated Summary"}

root@CyberNexus:~$
""", language="bash")