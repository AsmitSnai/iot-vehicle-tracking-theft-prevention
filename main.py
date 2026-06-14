import streamlit as st
import pandas as pd
import numpy as np
import time
import datetime
import math
import os

# ==========================================
# 1. BREATHTAKING DEEP UI/UX CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="IoT Vehicle Security Engine",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Deep Dark Theme CSS injection
st.markdown("""
    <style>
    /* Deep background and text colors */
    .stApp {
        background-color: #0A0E17;
        color: #E2E8F0;
    }
    /* Sidebar deep styling */
    [data-testid="stSidebar"] {
        background-color: #05070A !important;
        border-right: 1px solid #1E293B;
    }
    /* High-contrast neon metrics */
    [data-testid="stMetricValue"] {
        color: #00F0FF !important;
        font-weight: 800;
        text-shadow: 0px 0px 10px rgba(0, 240, 255, 0.3);
    }
    [data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
    }
    /* Primary Action Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #00C6FF 0%, #0072FF 100%);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0px 0px 15px rgba(0, 198, 255, 0.5);
    }
    /* Dataframes and tables */
    [data-testid="stDataFrame"] {
        border-radius: 8px;
        border: 1px solid #1E293B;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 2. SYSTEM ARCHITECTURE & LOGGING SETUP
# ==========================================
LOG_DIR = os.path.join(os.getcwd(), "data")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE_PATH = os.path.join(LOG_DIR, "telemetry_history.csv")

# Constants (Vectorized for GPU/CPU math optimization where applicable)
BANGALORE_CENTER_LAT = 12.9716
BANGALORE_CENTER_LON = 77.5946
GEOFENCE_RADIUS_METERS = 800.0

# Initialize Session State Variables (Prevents data loss on UI refresh)
if "system_lat" not in st.session_state: st.session_state.system_lat = BANGALORE_CENTER_LAT
if "system_lon" not in st.session_state: st.session_state.system_lon = BANGALORE_CENTER_LON
if "engine_lock" not in st.session_state: st.session_state.engine_lock = False
if "simulation_step" not in st.session_state: st.session_state.simulation_step = 0
if "telemetry_buffer" not in st.session_state: st.session_state.telemetry_buffer = []

# ==========================================
# 3. CORE PROCESSING ENGINE
# ==========================================
def calculate_haversine_distance(lat1, lon1, lat2, lon2):
    """Calculates spherical distance between coordinates in meters"""
    R = 6371000.0 # Earth radius in meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(d_phi / 2.0)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return R * c

# ==========================================
# 4. DASHBOARD UI & CONTROLS
# ==========================================
st.title("🛰️ Deep-Trace: Vehicle Tracking & Anti-Theft Operations")
st.markdown("---")

with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/e/e5/NASA_logo.svg", width=100) # Placeholder tech logo
    st.header("🎛️ Command Module")
    
    vehicle_state = st.selectbox(
        "Simulation Profile",
        ["Secure Parked", "Routine Transit", "Active Tampering", "Boundary Breach"]
    )
    
    st.markdown("---")
    st.header("🔐 Override Controls")
    
    if st.session_state.engine_lock:
        if st.button("🔓 DISENGAGE IMMOBILIZER"):
            st.session_state.engine_lock = False
            st.rerun()
    else:
        if st.button("🚨 ENGAGE KILL-SWITCH"):
            st.session_state.engine_lock = True
            st.rerun()

# ==========================================
# 5. KINEMATIC SIMULATION LOGIC
# ==========================================
st.session_state.simulation_step += 1
step = st.session_state.simulation_step

if vehicle_state == "Secure Parked":
    current_speed = 0.0
    status_label = "PARKED & SECURED"
elif vehicle_state == "Routine Transit":
    st.session_state.system_lat = BANGALORE_CENTER_LAT + (math.sin(step * 0.1) * 0.004)
    st.session_state.system_lon = BANGALORE_CENTER_LON + (math.cos(step * 0.1) * 0.004)
    current_speed = 45.2
    status_label = "IN TRANSIT"
elif vehicle_state == "Active Tampering":
    st.session_state.system_lat += 0.001
    st.session_state.system_lon += 0.001
    current_speed = 82.5
    status_label = "UNAUTHORIZED MOVEMENT"
elif vehicle_state == "Boundary Breach":
    st.session_state.system_lat = BANGALORE_CENTER_LAT + 0.015
    st.session_state.system_lon = BANGALORE_CENTER_LON + 0.015
    current_speed = 60.0
    status_label = "GEOFENCE BREACH DETECTED"

# Haversine Boundary Check
distance_from_center = calculate_haversine_distance(
    BANGALORE_CENTER_LAT, BANGALORE_CENTER_LON,
    st.session_state.system_lat, st.session_state.system_lon
)
geofence_breached = distance_from_center > GEOFENCE_RADIUS_METERS

# Override active tampering if engine is killed
if st.session_state.engine_lock and vehicle_state in ["Active Tampering", "Boundary Breach"]:
    current_speed = 0.0
    status_label = "VEHICLE IMMOBILIZED"

# ==========================================
# 6. DATA LOGGING PIPELINE
# ==========================================
timestamp_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
alert_flag = "GEOFENCE_BREACH" if geofence_breached else "NONE"
if st.session_state.engine_lock: alert_flag = "ENGINE_KILLED"

telemetry_data = {
    "Timestamp": timestamp_str,
    "Latitude": round(st.session_state.system_lat, 6),
    "Longitude": round(st.session_state.system_lon, 6),
    "Speed(km/h)": current_speed,
    "State": status_label,
    "Alert": alert_flag
}

st.session_state.telemetry_buffer.append(telemetry_data)
if len(st.session_state.telemetry_buffer) > 30: # Keep UI buffer clean
    st.session_state.telemetry_buffer.pop(0)

# Write to disk via Pandas
log_df = pd.DataFrame([telemetry_data])
log_df.to_csv(LOG_FILE_PATH, mode='a', header=not os.path.exists(LOG_FILE_PATH), index=False)

# ==========================================
# 7. DATA VISUALIZATION RENDERING
# ==========================================
# Top Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Status", status_label)
col2.metric("Velocity", f"{current_speed} km/h")
col3.metric("Anchor Distance", f"{round(distance_from_center, 1)} m")
col4.metric("Relay State", "LOCKED (Open)" if st.session_state.engine_lock else "ACTIVE (Closed)")

# Dynamic Warning Banners
if geofence_breached:
    st.error("⚠️ SYSTEM ALERT: Asset has breached the authorized virtual boundary.")
if st.session_state.engine_lock:
    st.warning("⚡ IGNITION CUT: The vehicle engine relay has been digitally severed.")

# Spatial Map Plotting
st.markdown("### 📡 Live Spatial Telemetry")
map_data = pd.DataFrame([{'lat': st.session_state.system_lat, 'lon': st.session_state.system_lon}])
st.map(map_data, zoom=14, use_container_width=True)

# Telemetry History Grid
st.markdown("### 📊 Encrypted Operations Log")
buffer_df = pd.DataFrame(st.session_state.telemetry_buffer).set_index("Timestamp")
st.dataframe(buffer_df, use_container_width=True)

# Export Data
csv_export = pd.DataFrame(st.session_state.telemetry_buffer).to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Secure CSV Logs", csv_export, "telemetry_export.csv", "text/csv")

# Automatic Loop Engine (Controls refresh rate)
time.sleep(1.5)
st.rerun()