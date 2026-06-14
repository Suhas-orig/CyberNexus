import streamlit as st

from utils.loader import load_data
from utils.theme import load_css

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Identity Intelligence",
    page_icon="👤",
    layout="wide"
)

load_css()

alerts, incidents, identities = load_data()

# ==========================================================
# HEADER
# ==========================================================

st.title("IDENTITY INTELLIGENCE")
st.caption("Privileged Identity Risk Monitoring & Behavioral Analysis")

# ==========================================================
# METRICS
# ==========================================================

critical = len(
    identities[
        identities["identity_severity"] == "CRITICAL"
    ]
)

high = len(
    identities[
        identities["identity_severity"] == "HIGH"
    ]
)

medium = len(
    identities[
        identities["identity_severity"] == "MEDIUM"
    ]
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Tracked Identities", len(identities))
c2.metric("Critical", critical)
c3.metric("High Risk", high)
c4.metric("Medium", medium)

# ==========================================================
# WATCHLIST
# ==========================================================

st.markdown("---")
st.subheader("🔴 HIGH RISK WATCHLIST")

watchlist = (
    identities
    .sort_values(
        "identity_risk_score",
        ascending=False
    )
    .head(6)
)

left, right = st.columns(2)

for i, (_, row) in enumerate(watchlist.iterrows()):

    if row["identity_severity"] == "CRITICAL":
        icon = "🔴"

    elif row["identity_severity"] == "HIGH":
        icon = "🟠"

    else:
        icon = "🟢"

    card = f"""
<div style="
background:#07130d;
border:1px solid #00ff88;
border-radius:12px;
padding:18px;
margin-bottom:18px;
box-shadow:0 0 14px rgba(0,255,120,.18);
">

<h3>{icon} {row['user_id']}</h3>

<b>Department</b><br>
{row['department']}

<br><br>

<b>Privilege</b><br>
{row['privilege_level']}

<hr>

<b>Identity Risk Score</b>

<h2 style="color:#00ff88;">
{row['identity_risk_score']}
</h2>

Highest Risk Event : {row['max_risk']}<br>

Average Risk : {round(row['avg_risk'],1)}<br>

Blast Radius : {row['max_blast_radius']}<br>

Alerts : {row['alert_count']}

</div>
"""

    if i % 2 == 0:
        left.markdown(card, unsafe_allow_html=True)
    else:
        right.markdown(card, unsafe_allow_html=True)

# ==========================================================
# COMPLETE WATCHLIST
# ==========================================================

st.markdown("---")
st.subheader("ALL IDENTITIES")

display = identities[
    [
        "user_id",
        "department",
        "privilege_level",
        "identity_risk_score",
        "max_risk",
        "avg_risk",
        "max_blast_radius",
        "identity_severity"
    ]
].sort_values(
    "identity_risk_score",
    ascending=False
)

st.dataframe(
    display,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# TERMINAL
# ==========================================================

st.markdown("---")

st.code(f"""
root@identity-engine:~$

Identity Monitoring Service

Status................ONLINE

Tracked Identities....{len(identities)}

Critical..............{critical}

High Risk.............{high}

Medium................{medium}

Top Priority:
Investigate identities with
Critical severity and
Identity Risk Score above 80.

Engine Recommendation:

• Review privileged accounts

• Validate unusual access behaviour

• Monitor blast radius growth

• Escalate critical identities

root@identity-engine:~$
""", language="bash")