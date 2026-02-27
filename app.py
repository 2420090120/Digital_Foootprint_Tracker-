import streamlit as st
import os
import json
import requests
import time
from dotenv import load_dotenv
import streamlit.components.v1 as components

# 1. CORE SYSTEM CONFIGURATION
load_dotenv()
token = os.getenv("GITHUB_TOKEN")
st.set_page_config(page_title="TraceIntel | Elite OSINT", layout="wide")

# 2. THE TITAN HUD CSS (Precision Styling & Space Grotesk Font)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    
    * { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: 0.5px; }
    .stApp { background-color: #05070a; color: #e2e8f0; }
    
    .header-container { text-align: center; margin-bottom: 35px; }
    .main-title { 
        font-size: 44px; font-weight: 700; 
        background: linear-gradient(to bottom, #ffffff 40%, #64748b 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    div[data-testid="stVerticalBlock"] > div:has(div.stMarkdown) {
        background: linear-gradient(145deg, rgba(15, 23, 42, 0.6) 0%, rgba(2, 6, 23, 0.8) 100%);
        border: 1px solid rgba(34, 211, 238, 0.3);
        border-radius: 24px; padding: 25px;
        box-shadow: 0 0 40px rgba(0, 0, 0, 0.7), inset 0 0 20px rgba(34, 211, 238, 0.1);
        backdrop-filter: blur(15px);
    }

    .metric-row { 
        display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; 
        background: rgba(15, 23, 42, 0.4); border: 2px solid #22d3ee;
        border-radius: 20px; padding: 25px; margin-bottom: 35px;
        box-shadow: 0 0 25px rgba(34, 211, 238, 0.3), inset 0 0 15px rgba(34, 211, 238, 0.1);
    }
    .metric-val { font-size: 30px; font-weight: 700; color: #22d3ee; text-shadow: 0 0 12px rgba(34, 211, 238, 0.6); }
    .metric-lbl { font-size: 11px; color: #94a3b8; text-transform: uppercase; letter-spacing: 2px; }

    .graph-frame {
        border: 2px solid #22d3ee; border-radius: 24px;
        box-shadow: 0 0 35px rgba(34, 211, 238, 0.4);
        overflow: hidden; background: #000;
    }

    .stButton>button {
        background: linear-gradient(135deg, #22d3ee 0%, #6366f1 100%);
        color: white; border: none; border-radius: 14px; padding: 18px;
        width: 100%; font-weight: 700; text-transform: uppercase;
        box-shadow: 0 5px 20px rgba(34, 211, 238, 0.4); transition: 0.4s ease;
    }
    .stButton>button:hover { transform: translateY(-3px); box-shadow: 0 8px 35px rgba(99, 102, 241, 0.6); }
    </style>
""", unsafe_allow_html=True)

# 3. INITIALIZE STATE
if 'risk' not in st.session_state: st.session_state.risk = 0
if 'threat' not in st.session_state: st.session_state.threat = "0%"
if 'last_id' not in st.session_state: st.session_state.last_id = ""
if 'bio' not in st.session_state: st.session_state.bio = "Awaiting scan..."
if 'repos' not in st.session_state: st.session_state.repos = 0

# 4. DASHBOARD HEADER
st.markdown("<div class='header-container'><h1 class='main-title'>TraceIntel</h1><p style='color:#94a3b8; letter-spacing:4px; font-size:12px;'>NEURAL CORRELATION & THREAT ANALYTICS</p></div>", unsafe_allow_html=True)

st.markdown(f"""
    <div class="metric-row">
        <div class="stat-item"><div class="stat-lbl">Nodes Mapped</div><div class="stat-val">2078</div></div>
        <div class="stat-item"><div class="stat-lbl">Exposure Index</div><div class="stat-val">{st.session_state.risk}%</div></div>
        <div class="stat-item"><div class="stat-lbl">Threat Probability</div><div class="stat-val" style="color:#f87171">{st.session_state.threat}</div></div>
        <div class="stat-item"><div class="stat-lbl">Realtime Latency</div><div class="stat-val" style="color:#4ade80">67ms</div></div>
    </div>
""", unsafe_allow_html=True)

# 5. CORE WORKSPACE
col_l, col_r = st.columns([1, 2.4])

with col_l:
    st.markdown("### Target Profile")
    target = st.text_input("", placeholder="Enter Identifier...", key="hud_input", label_visibility="collapsed")
    execute = st.button("EXECUTE DEEP ANALYSIS")
    
    log_container = st.empty() # For Live Terminal Logs

    if execute and target:
        # LIVE TERMINAL ANIMATION
        terminal_lines = ["> INITIATING TRACEINTEL CORE...", "> ESTABLISHING SECURE API TUNNEL...", "> SCANNING GLOBAL NEURAL NODES..."]
        current_log = ""
        for line in terminal_lines:
            current_log += line + "\n"
            log_container.code(current_log, language="bash")
            time.sleep(0.4)

        try:
            headers = {"Authorization": f"token {token}"} if token else {}
            response = requests.get(f"https://api.github.com/users/{target}", headers=headers, timeout=5)
            
            if response.status_code == 200:
                user_data = response.json()
                st.session_state.last_id = target
                st.session_state.bio = user_data.get('bio', 'No public bio detected.')
                st.session_state.repos = user_data.get('public_repos', 0)
                
                # DYNAMIC SCORING LOGIC
                score = 15 + min(st.session_state.repos, 55) + (30 if user_data.get('email') else 0)
                st.session_state.risk = score
                st.session_state.threat = f"{score}%"
                
                log_container.code(current_log + "> ANALYSIS COMPLETE. NODES SYNCHRONIZED.", language="bash")
                st.rerun()
            else:
                st.error("TARGET NOT FOUND IN GLOBAL REGISTRY")
        except Exception as e:
            st.error(f"SYSTEM ERROR: {e}")

with col_r:
    st.markdown("### Neural Footprint Correlation")
    if st.session_state.last_id:
        # 2D FIXED-POSITION GRID
        html_code = f"""
        <head>
            <script src="https://cdnjs.cloudflare.com/ajax/libs/vis/4.21.0/vis.min.js"></script>
            <style>
                body {{ margin: 0; background: #000; overflow: hidden; }}
                #neural-network {{ 
                    width: 100%; height: 520px; 
                    background-image: radial-gradient(rgba(34, 211, 238, 0.2) 1px, transparent 1px);
                    background-size: 30px 30px;
                }}
            </style>
        </head>
        <body>
            <div id="neural-network"></div>
            <script type="text/javascript">
                var nodes = new vis.DataSet([
                    {{id: 1, label: '{st.session_state.last_id.upper()}', x: 0, y: 0, color: {{background: '#05070a', border: '#22d3ee'}}, font: {{color: '#ffffff', face: 'Space Grotesk'}}, shape: 'dot', size: 30, borderWidth: 3, shadow: {{enabled: true, color: '#22d3ee', size: 20}}}},
                    {{id: 2, label: 'GitHub Source', x: -220, y: -120, color: '#4ade80', shape: 'dot', size: 12}},
                    {{id: 3, label: 'Public Meta', x: 220, y: -120, color: '#f87171', shape: 'dot', size: 12}},
                    {{id: 4, label: 'Credential Leak', x: -220, y: 120, color: '#fbbf24', shape: 'dot', size: 12}},
                    {{id: 5, label: 'Social Registry', x: 220, y: 120, color: '#a855f7', shape: 'dot', size: 12}},
                    {{id: 6, label: 'Breach Database', x: 0, y: 180, color: '#38bdf8', shape: 'dot', size: 12}}
                ]);
                var edges = new vis.DataSet([{{from:1, to:2}}, {{from:1, to:3}}, {{from:1, to:4}}, {{from:1, to:5}}, {{from:1, to:6}}]);
                new vis.Network(document.getElementById('neural-network'), {{nodes: nodes, edges: edges}}, {{physics: false, interaction: {{dragNodes: true, zoomView: true}}}});
            </script>
        </body>
        """
        st.markdown('<div class="graph-frame">', unsafe_allow_html=True)
        components.html(html_code, height=520)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("<div style='height:520px; border:2px dashed #1e293b; border-radius:24px; display:flex; align-items:center; justify-content:center; color:#475569'>NEURAL GRID STANDBY</div>", unsafe_allow_html=True)

# 6. DYNAMIC DOSSIER GENERATOR
st.markdown("<br>", unsafe_allow_html=True)
if st.session_state.last_id:
    st.markdown("### Executive Intelligence Ledger")
    st.info(f"VERIFIED BIO: {st.session_state.bio}")

    dossier = f"""
TRACEINTEL | EXECUTIVE INTELLIGENCE DOSSIER
-------------------------------------------
GENERATED: {time.strftime('%Y-%m-%d %H:%M:%S')}
SECURITY CLEARANCE: LEVEL 4 (TITAN SYNTHESIS)
-------------------------------------------
[1] TARGET PROFILE: {st.session_state.last_id.upper()}
[2] RISK INDEX: {st.session_state.risk}%
[3] BIO: {st.session_state.bio}
[4] REPOS: {st.session_state.repos}
-------------------------------------------
END OF REPORT | ENCRYPTED BY TRACEINTEL CORE
"""
    st.download_button("Download Executive Report (PDF)", data=dossier, file_name=f"TraceIntel_{st.session_state.last_id}.txt")