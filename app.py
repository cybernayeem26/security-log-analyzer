import streamlit as st
import time
from analyzer import analyze_logs, export_csv


# =========================
# ✅ MUST BE FIRST STREAMLIT COMMAND
# =========================
st.set_page_config(page_title="SOC Log Analyzer", layout="wide")


# =========================
# 🔥 SEVERITY FUNCTION
# =========================
def get_severity(count):
    if count >= 5:
        return "🔴 CRITICAL"
    elif count >= 3:
        return "🟠 HIGH"
    else:
        return "🟡 MEDIUM"


# =========================
# 🧠 ENTERPRISE HEADER
# =========================
st.markdown(
"""
<div style="
    background: linear-gradient(90deg, #000000, #0a0a0a);
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #2b2b2b;
    text-align: center;
">
    <h1 style="color:#00ff88; margin-bottom:5px;">
        🛡 Enterprise SOC Dashboard
    </h1>
    <h4 style="color:#bbbbbb;">
        Security Log Monitoring • Threat Detection • Incident Analysis
    </h4>
</div>
""",
unsafe_allow_html=True
)

st.markdown("---")


# =========================
# 🧠 BOOT EFFECT (RUN ONCE)
# =========================
if "loaded" not in st.session_state:

    st.markdown("# 🧠 Initializing Security Scanner...")

    placeholder = st.empty()
    text = "SYSTEM READY: SECURITY LOG ANALYZER ONLINE"

    for i in range(len(text) + 1):
        placeholder.markdown(f"### `{text[:i]}`")
        time.sleep(0.02)

    st.session_state.loaded = True


# =========================
# 🛡 TITLE
# =========================
st.title("🛡️ SOC SECURITY LOG ANALYZER")
st.caption("⚡ Real-time Log Inspection • Brute Force Detection • Threat Monitoring")


# =========================
# 📂 FILE UPLOAD
# =========================
uploaded_file = st.file_uploader("Upload Log File (.log / .txt)", type=["log", "txt"])


# =========================
# 🚀 MAIN LOGIC START
# =========================
if uploaded_file:

    file_path = "temp.log"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Run analyzer
    result = analyze_logs(file_path)

    # Export CSV report
    export_csv(result)


    # =========================
    # 📊 SYSTEM OVERVIEW
    # =========================
    st.markdown("## 📊 SYSTEM SECURITY OVERVIEW")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="padding:15px; border-radius:10px; background:#111; border:1px solid #333;">
            <h4 style="color:#00b7ff;">📄 Total Logs</h4>
            <h2 style="color:white;">{result["total_logs"]}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="padding:15px; border-radius:10px; background:#111; border:1px solid #333;">
            <h4 style="color:#ff4d4d;">❌ Failed Attempts</h4>
            <h2 style="color:white;">{result["failed_attempts"]}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="padding:15px; border-radius:10px; background:#111; border:1px solid #333;">
            <h4 style="color:#00ff88;">🔓 Successful Logins</h4>
            <h2 style="color:white;">{result["successful_logins"]}</h2>
        </div>
        """, unsafe_allow_html=True)


    st.markdown("---")


    # =========================
    # 🚨 INCIDENT DASHBOARD
    # =========================
    st.markdown("## 🚨 Security Incident Dashboard")

    if result["suspicious_ips"]:
        for ip, count in result["suspicious_ips"].items():

            severity = get_severity(count)

            color = "#ff3b3b" if count >= 5 else "#ffae42" if count >= 3 else "#ffd43b"

            st.markdown(
            f"""
            <div style="
                background:#0f0f0f;
                border-left:5px solid {color};
                padding:15px;
                margin-bottom:10px;
                border-radius:8px;
            ">
                <h4 style="color:{color};">⚠ Incident Detected</h4>
                <p>🌐 IP Address: <b>{ip}</b></p>
                <p>🔁 Failed Attempts: <b>{count}</b></p>
                <p>🚨 Severity: <b>{severity}</b></p>
                <p>📍 Status: <b>Under Investigation</b></p>
            </div>
            """,
            unsafe_allow_html=True
            )
    else:
        st.success("🟢 No active security incidents detected")


    st.markdown("---")


    # =========================
    # 💻 SOC CONSOLE (REAL FEED)
    # =========================
    st.markdown("## 💻 Security Event Console")

    with st.container():
        st.markdown("""
        <div style="
            background:#000;
            color:#00ff88;
            padding:15px;
            border-radius:10px;
            border:1px solid #333;
            font-family: monospace;
            height:200px;
            overflow:auto;
        ">
        """, unsafe_allow_html=True)

        if result["suspicious_ips"]:
            for ip, count in result["suspicious_ips"].items():
                st.markdown(f"[ALERT] Brute force detected from {ip} | Attempts: {count}")

        st.markdown("</div>", unsafe_allow_html=True)


    st.markdown("---")


    # =========================
    # 📁 RAW FORENSIC REPORT
    # =========================
    st.markdown("## 📁 RAW SECURITY REPORT")
    st.json(result)