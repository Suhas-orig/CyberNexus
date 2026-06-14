import streamlit as st
import time

from utils.theme import load_css

st.set_page_config(
    page_title="CyberNexus",
    layout="wide"
)

load_css()

st.markdown(
"""
# CYBERNEXUS

### AI Powered Insider Threat Detection Platform
"""
)

st.markdown("---")

terminal = st.empty()

progress = st.progress(0)

boot_lines = [

"[ OK ] Loading Kernel...",
"[ OK ] Mounting Threat Database...",
"[ OK ] Starting Threat Engine...",
"[ OK ] Loading Identity Intelligence...",
"[ OK ] Loading Incident Correlation Engine...",
"[ OK ] Initializing Behavioral Analytics...",
"[ OK ] Connecting AI Analyst...",
"[ OK ] Loading Detection Rules...",
"[ OK ] Loading SOC Dashboard...",
"[ OK ] Monitoring Critical Assets...",
"[ OK ] Verifying Telemetry Streams...",
"[ OK ] Loading Threat Intelligence...",
"[ OK ] Establishing Secure Session...",
"[ OK ] Authenticating Operator...",
"[ OK ] Starting CyberNexus Services..."

]

boot_text = ""

for i,line in enumerate(boot_lines):

    boot_text += line + "\n"

    terminal.code(
f"""
root@CyberNexus:~$ boot

{boot_text}

█
""",
language="bash"
    )

    progress.progress(int((i+1)/len(boot_lines)*100))

    time.sleep(.28)

terminal.code(
"""
root@CyberNexus:~$

SYSTEM STATUS

Threat Engine...............ONLINE

Identity Engine............ONLINE

Incident Engine............ONLINE

Behavior Engine............ONLINE

AI Analyst.................ONLINE

Telemetry..................ONLINE

Monitoring.................ACTIVE

root@CyberNexus:~$ █
""",
language="bash"
)

st.success("SYSTEM READY")

st.markdown("---")

st.markdown("""
## Welcome Operator

CyberNexus has successfully initialized.

Navigate using the sidebar.

### Available Modules

 SOC Dashboard

 Investigation Console

 Identity Intelligence

 AI Analyst

---

*"Every login begins with situational awareness."*
""")