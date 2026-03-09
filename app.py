import streamlit as st
from PIL import Image

# ==== CONFIGURATION ====
st.set_page_config(
    page_title="Smart Entry System",
    page_icon="🚪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==== CUSTOM CSS ====
st.markdown("""
    <style>
    /* Global font and colors */
    html, body, [class*="css"] {
        font-family: "Segoe UI", sans-serif;
        color: #333333;
    }
    .css-18e3th9 {
        background-color: #f5f7fa;  /* Light background */
    }
    .stButton > button {
        background-color: #4CAF50;  /* Green buttons */
        color: white;
        border-radius: 8px;
        padding: 10px 16px;
        font-size: 16px;
    }
    .stButton > button:hover {
        background-color: #45a049;
    }
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #2c3e50;
    }
    footer {
        visibility: hidden;
    }
    </style>
""", unsafe_allow_html=True)

# ==== HEADER ====
col_logo, col_title = st.columns([1, 6])
with col_logo:
    logo_path = "static/logo.png"  # Place your logo in static/
    # if os.path.exists(logo_path):
    #     st.image(logo_path, width=80)
with col_title:
    st.title("🚪 Smart Entry System")
    st.caption("AI-Powered Facial Recognition & Smart Access Control")

# ==== HERO SECTION ====
st.markdown("---")
st.markdown("""
### 👋 Welcome to your Smart Entry Dashboard
This system combines **real-time face detection (YOLOv8)** and **facial recognition (InsightFace)** to secure and monitor access to your premises.

✅ **Features:**
- 🔥 Live Camera Feed with Recognition
- 📜 Records and Snapshots Archive
- 📈 Analytics Dashboard
- 👥 Manage Known Faces
- ⚙️ Configurable Settings

Use the **sidebar** to navigate between pages.
""")

# ==== CALL-TO-ACTION BUTTONS ====
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📷 Start Live Camera"):
        st.switch_page("pages/live_camera.py")
with col2:
    if st.button("📜 View Records"):
        st.switch_page("pages/records.py")
with col3:
    if st.button("📈 Open Analytics"):
        st.switch_page("pages/analytics.py")

# ==== FOOTER ====
st.markdown("---")
st.markdown("""
<small>© 2025 Smart Entry Systems | Secure Access. Smart Monitoring.</small>
""", unsafe_allow_html=True)
