import streamlit as st
import pandas as pd
from datetime import datetime, timezone

st.set_page_config(page_title="NEXUS-AI | Command Centre", page_icon="✦", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp{background:radial-gradient(ellipse at 78% 0%,#30205a 0%,transparent 34%),radial-gradient(ellipse at 10% 55%,#102b45 0%,transparent 32%),#080b18;color:#eef0ff;font-family:'DM Sans',sans-serif}
.block-container{padding-top:2.2rem;max-width:1500px}h1,h2,h3{font-family:'Space Grotesk',sans-serif!important}
[data-testid="stSidebar"]{background:rgba(9,12,27,.96);border-right:1px solid #ffffff16}
[data-testid="stMetric"]{background:linear-gradient(145deg,rgba(35,34,68,.86),rgba(15,23,44,.9));border:1px solid #9b8cff30;border-radius:16px;padding:17px;box-shadow:0 12px 35px #0003}
[data-testid="stMetricLabel"]{color:#a4abc7!important}[data-testid="stMetricValue"]{color:#f6f4ff!important;font-family:'Space Grotesk',sans-serif}
.panel{background:linear-gradient(145deg,rgba(27,31,59,.88),rgba(13,18,37,.92));border:1px solid #a78bfa2b;border-radius:18px;padding:22px;box-shadow:0 18px 45px #0003;min-height:100%}
.eyebrow{color:#70dff4;letter-spacing:2px;font-size:10px;font-weight:700}
.agent{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid #ffffff12}.agent:last-child{border:0}
.agent-icon{width:37px;height:37px;border-radius:12px;display:grid;place-items:center;font-size:18px;background:#a78bfa20;border:1px solid #a78bfa45}
.agent-name{font-weight:700;color:#f3f2ff;font-size:14px}.agent-role{color:#929bb9;font-size:11px;margin-top:3px}
.pill{margin-left:auto;border-radius:30px;padding:5px 9px;font-size:10px;background:#34d39920;color:#6ee7b7;border:1px solid #34d39945}
.core{text-align:center;padding:22px 8px 14px}.orb{width:180px;height:180px;border-radius:50%;margin:8px auto 18px;display:grid;place-items:center;position:relative;background:radial-gradient(circle at 35% 28%,#c4b5fd 0%,#7655dc 20%,#28205e 52%,#101a3c 72%);box-shadow:0 0 35px #8b5cf688,0 0 90px #4f46e555,inset -15px -18px 35px #080b22;animation:float 4s ease-in-out infinite}
.orb:before,.orb:after{content:'';position:absolute;inset:-15px;border:1px solid #6ee7ff8a;border-radius:50%;transform:rotateX(65deg) rotateZ(25deg);box-shadow:0 0 20px #38bdf855}
.orb:after{inset:-28px;border-color:#c084fc70;transform:rotateX(70deg) rotateZ(-35deg)}
.orb span{font:700 20px 'Space Grotesk';letter-spacing:3px;text-shadow:0 0 15px white}
@keyframes float{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-9px) rotate(3deg)}}
div.stButton>button{border:1px solid #a78bfa55;border-radius:10px;background:linear-gradient(110deg,#7251d5,#276b9f);color:white;font-weight:600}
.small-muted{color:#8992b0;font-size:11px}
</style>
""", unsafe_allow_html=True)

agents=[("✦","Supervisor","Task routing & delegation","Orchestrating"),("⌕","Research","Knowledge retrieval","Searching"),("◈","Analysis","Reasoning & validation","Ready"),("✉","Response","Customer communication","Ready"),("⚑","Escalation","Human review queue","Standby")]
with st.sidebar:
    st.markdown("## ✦ NEXUS<span style='color:#62dcf5'>.AI</span>",unsafe_allow_html=True)
    st.caption("INTELLIGENCE OS");st.divider();st.markdown("**WORKSPACE**")
    page=st.radio("Navigation",["Overview","Agent network","Conversations","Knowledge base","Analytics","Settings"],label_visibility="collapsed")
    st.divider();st.markdown("**SYSTEM STATUS**");st.success("Command centre online");st.caption("Prototype mode · Demo data")
st.markdown('<div class="eyebrow">✦ YOUR AI OPERATIONS, IN SYNC</div>',unsafe_allow_html=True)
st.title("NEXUS command centre")
st.markdown("<p class='small-muted'>A unified view of your multi-agent support intelligence.</p>",unsafe_allow_html=True)
if page=="Overview":
    a,b,c,d=st.columns(4);a.metric("Conversations handled","2,840","+12.8%");b.metric("Avg. resolution time","1m 42s","-18.4%");c.metric("Resolution rate","94.6%","+3.2%");d.metric("AI tokens processed","8.2M","+8.1%")
    left,right=st.columns([1.05,1])
    with left:
        st.markdown('<div class="panel"><div class="eyebrow">LIVE ORCHESTRATION</div><h3>Neural command core</h3><div class="core"><div class="orb"><span>NEXUS</span></div><b>5 agents connected</b><p class="small-muted">Supervisor-led intelligence network</p></div></div>',unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="eyebrow">YOUR SPECIALIST TEAM</div><h3>Agent network</h3>',unsafe_allow_html=True)
        for icon,name,role,status in agents:
            st.markdown(f'<div class="agent"><div class="agent-icon">{icon}</div><div><div class="agent-name">{name}</div><div class="agent-role">{role}</div></div><span class="pill">{status}</span></div>',unsafe_allow_html=True)
        st.markdown('</div>',unsafe_allow_html=True)
    st.markdown("### Recent support cases")
    st.dataframe(pd.DataFrame([["NX-2048","Unexpected renewal charge","Olivia Chen","Billing","High","In progress"],["NX-2047","Unable to access workspace","Marcus Lee","Technical","Medium","Researching"],["NX-2046","Request for data export","Ava Patel","Account","Low","Resolved"]],columns=["Case","Issue","Customer","Category","Priority","Status"]),use_container_width=True,hide_index=True)
elif page=="Agent network":
    st.header("Specialist agent network")
    for icon,name,role,status in agents:
        with st.container(border=True):
            st.subheader(f"{icon}  {name}");st.caption(role);st.info(f"Status: {status}")
elif page=="Conversations":
    st.header("Support conversations");st.info("Inbox prototype. Connect the LangGraph supervisor to enable live processing.")
    prompt=st.chat_input("Describe a customer support issue...")
    if prompt:
        st.chat_message("user").write(prompt)
        st.chat_message("assistant").write("Demo mode: request received. Live agent orchestration is not connected yet.")
elif page=="Knowledge base":
    st.header("Knowledge base");st.info("Document upload interface for the planned RAG ingestion pipeline.")
    st.file_uploader("Choose knowledge documents",type=["pdf","txt","md"],accept_multiple_files=True)
elif page=="Analytics":
    st.header("Operations analytics");st.warning("Illustrative prototype data, not live production telemetry.")
    st.bar_chart(pd.DataFrame({"Resolved":[34,42,39,51,48,57,62],"Escalated":[5,4,7,6,5,4,3]},index=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]))
else:
    st.header("Settings");st.info("Add provider keys and database credentials as server-side secrets before enabling live agents.")
    st.code("OPENAI_API_KEY=••••••••\nDATABASE_URL=••••••••\nREDIS_URL=••••••••")
st.divider();st.caption("NEXUS-AI · Prototype dashboard · "+datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))
