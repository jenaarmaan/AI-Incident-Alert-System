import streamlit as st
import pandas as pd
import time
from datetime import datetime
import plotly.express as px
from faker import Faker
import random

# Page Config
st.set_page_config(
    page_title="Guardian AI | Incident Alert System",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded",
)

fake = Faker()

# Custom CSS for Premium Design
def local_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    :root {
        --primary: #FF4B4B;
        --secondary: #1E1E2E;
        --accent: #00D1FF;
        --background: #0F0F1A;
        --glass: rgba(255, 255, 255, 0.05);
        --glass-border: rgba(255, 255, 255, 0.1);
    }

    * {
        font-family: 'Outfit', sans-serif;
    }

    .stApp {
        background-color: var(--background);
        color: #FFFFFF;
    }

    /* Glassmorphism containers */
    .glass-card {
        background: var(--glass);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid var(--glass-border);
        padding: 20px;
        margin-bottom: 20px;
        transition: transform 0.3s ease;
    }

    .glass-card:hover {
        transform: translateY(-5px);
        border-color: var(--accent);
    }

    /* Custom Header */
    .header-text {
        background: linear-gradient(90deg, #FF4B4B, #FF8E8E);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
        margin-bottom: 0;
    }

    .sub-text {
        color: #A0A0A0;
        font-size: 1.1rem;
        margin-top: -10px;
        margin-bottom: 30px;
    }

    /* Metric Cards */
    .metric-container {
        display: flex;
        justify-content: space-between;
        gap: 20px;
    }

    .metric-box {
        flex: 1;
        text-align: center;
        padding: 15px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid var(--glass-border);
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 700;
    }

    .metric-label {
        font-size: 0.8rem;
        text-transform: uppercase;
        color: #888;
    }

    /* Simulation Pulse */
    .pulse-container {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #00FF00;
        font-weight: 600;
    }

    .pulse {
        width: 10px;
        height: 10px;
        background: #00FF00;
        border-radius: 50%;
        box-shadow: 0 0 0 0 rgba(0, 255, 0, 1);
        animation: pulse-green 2s infinite;
    }

    @keyframes pulse-green {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 0, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(0, 255, 0, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 0, 0); }
    }

    /* Override Streamlit components */
    .stButton>button {
        background: linear-gradient(135deg, #FF4B4B 0%, #D32F2F 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 25px;
        font-weight: 600;
        width: 100%;
    }

    .stButton>button:hover {
        box-shadow: 0 0 15px rgba(255, 75, 75, 0.4);
    }

    /* Status Badges */
    .status-badge {
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .status-critical { background: rgba(255, 75, 75, 0.2); color: #FF4B4B; border: 1px solid #FF4B4B; }
    .status-warning { background: rgba(255, 165, 0, 0.2); color: #FFA500; border: 1px solid #FFA500; }
    .status-resolved { background: rgba(0, 255, 0, 0.2); color: #00FF00; border: 1px solid #00FF00; }

    </style>
    """, unsafe_allow_html=True)

# Initialize Session State
if 'incidents' not in st.session_state:
    st.session_state.incidents = [
        {"id": "INC-001", "type": "Model Drift", "severity": "Warning", "status": "In Progress", "timestamp": "2024-04-14 10:20:00", "description": "Llama-3 latency increased by 40% in production cluster A."},
        {"id": "INC-002", "type": "Hallucination Alert", "severity": "Critical", "status": "Open", "timestamp": "2024-04-14 11:45:00", "description": "High toxicity detected in customer support chatbot responses."},
    ]

def add_incident(failure_type, severity, description):
    new_inc = {
        "id": f"INC-{len(st.session_state.incidents) + 1:03d}",
        "type": failure_type,
        "severity": severity,
        "status": "Open",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "description": description
    }
    st.session_state.incidents.insert(0, new_inc)
    st.toast(f"New {severity} Incident Detected: {failure_type}", icon="🚨")

# App Layout
local_css()

# Sidebar - Simulation Control
with st.sidebar:
    st.image("hero.png", use_container_width=True)
    st.markdown("<h2 style='color: white;'>🛠️ Simulation Control</h2>", unsafe_allow_html=True)
    st.write("Trigger failure modes to test the alert system.")
    
    failure_type = st.selectbox("Failure Mode", ["Model Drift", "Hallucinations", "API Downtime", "Data Contamination", "Adversarial Attack", "High Latency"])
    severity = st.select_slider("Severity Level", options=["Low", "Warning", "Critical"])
    
    if st.button("🚨 TRIGGER INCIDENT"):
        add_incident(failure_type, severity, f"System generated failure: {failure_type} detected during automated cross-check.")
        st.success(f"Incident {failure_type} Triggered!")

    st.divider()
    
    if st.button("🔍 RUN NEURAL SCAN"):
        with st.status("Scanning System Nodes...", expanded=True) as status:
            st.write("Checking Latency...")
            time.sleep(1)
            st.write("Verifying Model Weights...")
            time.sleep(1)
            st.write("Analyzing Output Distribution...")
            time.sleep(1)
            status.update(label="Scan Complete: 0 New Issues", state="complete", expanded=False)

    st.divider()
    st.markdown("""
        <div class="pulse-container">
            <div class="pulse"></div>
            Real-time Monitoring Active
        </div>
    """, unsafe_allow_html=True)

# Main Dashboard
col_id1, col_id2 = st.columns([1, 4])
with col_id1:
    st.image("https://cdn-icons-png.flaticon.com/512/2592/2592301.png", width=80)
with col_id2:
    st.markdown("<h1 class='header-text' style='margin-bottom:0;'>Guardian AI</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-text'>Real-time ML Incident Detection & Response Dashboard</p>", unsafe_allow_html=True)

# Metrics Grid
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Active Incidents</div>
            <div class="metric-value" style="color: #FF4B4B;">{len([i for i in st.session_state.incidents if i['status'] != 'Resolved'])}</div>
        </div>
    """, unsafe_allow_html=True)
with col2:
    critical_count = len([i for i in st.session_state.incidents if i['severity'] == 'Critical' and i['status'] != 'Resolved'])
    st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Critical Alerts</div>
            <div class="metric-value" style="color: #FF4B4B;">{critical_count}</div>
        </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">Avg Response Time</div>
            <div class="metric-value" style="color: #00D1FF;">4.2m</div>
        </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown(f"""
        <div class="glass-card">
            <div class="metric-label">System Uptime</div>
            <div class="metric-value" style="color: #00FF00;">99.9%</div>
        </div>
    """, unsafe_allow_html=True)

# Incident Feed
st.markdown("### ⏺️ Live Incident Feed")
df = pd.DataFrame(st.session_state.incidents)

for idx, row in df.iterrows():
    severity_color = "#FF4B4B" if row['severity'] == "Critical" else ("#FFA500" if row['severity'] == "Warning" else "#00D1FF")
    
    with st.container():
        st.markdown(f"""
            <div style="background: rgba(255,255,255,0.02); border-left: 5px solid {severity_color}; padding: 15px; border-radius: 5px; margin-bottom:10px;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <span style="font-weight: 800; color: #888;">{row['id']}</span> | 
                        <span style="font-weight: 600; font-size: 1.1rem;">{row['type']}</span>
                    </div>
                    <div style="font-size: 0.8rem; color: #666;">{row['timestamp']}</div>
                </div>
                <div style="margin: 10px 0; font-size: 0.9rem; color: #CCC;">{row['description']}</div>
            </div>
        """, unsafe_allow_html=True)
        
        c1, c2, c3 = st.columns([1, 4, 1])
        with c1:
            st.markdown(f"<span class='status-badge status-{row['severity'].lower()}'>{row['severity']}</span>", unsafe_allow_html=True)
        with c3:
            if row['status'] != 'Resolved':
                if st.button("Mark Resolved", key=f"res_{row['id']}"):
                    st.session_state.incidents[idx]['status'] = 'Resolved'
                    st.toast(f"Incident {row['id']} Resolved", icon="✅")
                    time.sleep(0.5)
                    st.rerun()
            else:
                st.markdown("<span class='status-badge status-resolved'>Resolved</span>", unsafe_allow_html=True)
    st.divider()

# Visualizations
st.markdown("### 📊 Analytics Cluster")
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    fig_sev = px.pie(df, names='severity', title='Severity Composition', 
                     color_discrete_map={'Critical': '#FF4B4B', 'Warning': '#FFA500', 'Low': '#00D1FF'},
                     hole=0.6)
    fig_sev.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)', 
        font_color='white',
        margin=dict(t=40, b=0, l=0, r=0)
    )
    st.plotly_chart(fig_sev, use_container_width=True)

with col_chart2:
    type_counts = df['type'].value_counts().reset_index()
    fig_type = px.bar(type_counts, x='type', y='count', title='Top Failure Modes',
                      color='type', color_discrete_sequence=px.colors.sequential.Reds)
    fig_type.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)', 
        font_color='white',
        showlegend=False
    )
    st.plotly_chart(fig_type, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #555; font-size: 0.8rem;'>GUARDIAN AI INCIDENT SYSTEM v1.0.45 | SECURE LINK ENCRYPTED | DAY 45</p>", unsafe_allow_html=True)
