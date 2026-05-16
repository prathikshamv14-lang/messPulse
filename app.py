import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MessPulse",
    page_icon="🍲",
    layout="wide"
)

# ---------------- LOGIN SYSTEM ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.markdown("""
    <style>
.stApp {
    background:
    linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.45)),
    url("https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=2070&auto=format&fit=crop");
    back-filter: blur(12px);

    background-size: cover;
    background-position: center;
    background-attachment: fixed;

    backdrop-filter: blur(12px);
}

    .login-box {
    background:
    linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.45)),
    url("https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=2070&auto=format&fit=crop");
    filter: blur(8px);
    background-size: cover;
    background-position: center;

    border-radius: 25px;
    padding: 50px;

    width: 70%;
    margin: auto;
    margin-top: 40px;

    backdrop-filter: blur(10px);

    box-shadow: 0px 8px 30px rgba(0,0,0,0.35);
}
    .main-title {
    text-align: center;
    font-size: 70px;
    font-weight: 800;
    color: #FFD93D;
    text-shadow: 3px 3px 10px rgba(0,0,0,0.8);
}
.sub-title {
    text-align: center;
    font-size: 28px;
    color: white;
    text-shadow: 2px 2px 8px rgba(0,0,0,0.9);
    font-weight: 600;
}

/* INPUT LABELS */
/* LABELS */
label {
    color: white !important;
    font-size: 34px !important;
    font-weight: bold !important;
    letter-spacing: 1px;
    text-shadow: 
        3px 3px 12px black,
        0px 0px 15px black;
}

/* INPUT BOX TEXT */
.stTextInput input {
    color: black !important;
    font-size: 18px;
    font-weight: 600;
    background-color: rgba(255,255,255,0.95);
}    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="main-title">
🍲 MessPulse
</div>

<div class="sub-title">
Smart Hostel Dining Experience ✨
</div>    """, unsafe_allow_html=True)

    username = st.text_input(
        "👧 Enter Your Name",
        key="login_name"
    )

    room = st.text_input(
        "🚪 Enter Room Number",
        key="login_room"
    )

    if st.button("✨ Login"):

        if username and room:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.rerun()

        else:
            st.warning("Please fill all details")

    st.stop()
# ---------------- CSS ----------------


st.markdown("""
<style>

.stApp {
    background:
    linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.45)),
    url("https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=2070&auto=format&fit=crop");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;

    backdrop-filter: blur(12px);
}

.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;

    width: 100%;
    height: 100%;

    background:
    linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.45)),
    url("https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=2070&auto=format&fit=crop");

    background-size: cover;
    background-position: center;

    filter: blur(8px);

    transform: scale(1.05);

    z-index: -1;
}

h1, h2, h3, p, label {
    color: white !important;
}

[data-testid="stDataFrame"] {
    background-color: rgba(255,255,255,0.92);
    border-radius: 15px;
    padding: 10px;
}

.stButton button {
    background: linear-gradient(135deg,#ff4b4b,#ff7676);
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox select {
    background-color: rgba(255,255,255,0.9);
    color: black;
    border-radius: 10px;
}
[data-testid="stToast"] {
    background: rgba(0,0,0,0.8) !important;
    color: white !important;
    border-radius: 12px !important;
}

[data-testid="stToast"] * {
    color: white !important;
    font-weight: bold !important;
}

div[data-testid="stAlert"] {
    background-color: rgba(0,0,0,0.75) !important;
    color: white !important;
    border-radius: 12px !important;
    font-weight: bold;
}

div[data-testid="stAlert"] p {
    color: white !important;
    font-size: 16px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(f"""
<div style='text-align:center; padding-top:20px;'>

<h1 style='font-size:60px;'>
🍲 MessPulse
</h1>

<p style='font-size:22px;'>
Welcome, {st.session_state.username} 👋
</p>

<p style='font-size:18px;'>
Your daily companion for a better dining experience.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- TABS ----------------

tab1, tab2, tab3, tab4 = st.tabs([
    "🍽️ Weekly Menu", 
    "⭐ Share Your Thoughts", 
    "📊 Insights",
    "📡 Live Pulse"
])

# ---------------- TAB 1 ----------------

with tab1:

    st.header("📋 Weekly Hostel Menu")

    menu_data = {
        "Meal": ["Breakfast", "Lunch", "Snacks", "Dinner"],

        "Monday": [
            "Poha & Chai",
            "Dal Tadka & Rice",
            "Samosa",
            "Paneer Butter Masala"
        ],

        "Tuesday": [
            "Paratha",
            "Veg Biryani",
            "Biscuits",
            "Chicken Curry"
        ],

        "Wednesday": [
            "Idli Sambhar",
            "Rajma Chawal",
            "Pakora",
            "Aloo Gobhi"
        ],

        "Thursday": [
            "Upma",
            "Chole Bhature",
            "Tea & Bun",
            "Mix Veg"
        ],

        "Friday": [
            "Dosa",
            "Egg Curry",
            "Sandwich",
            "Fish/Paneer Fry"
        ],

        "Saturday": [
            "Puri Bhaji",
            "Kadhai Paneer",
            "Maggi",
            "Jeera Rice"
        ],

        "Sunday": [
            "Pancakes",
            "Special Thali",
            "Cutlet",
            "Pasta"
        ]
    }

    menu_df = pd.DataFrame(menu_data)

    st.dataframe(
        menu_df,
        use_container_width=True,
        hide_index=True
    )

# ---------------- TAB 2 ----------------

with tab2:

    st.header("⭐ Share Your Thoughts")

    c1, c2 = st.columns(2)

    with c1:

        name = st.text_input(
            "Your Name",
            key="feedback_name"
        )

        meal = st.selectbox(
            "Meal",
            ["Breakfast", "Lunch", "Snacks", "Dinner"],
            key="meal_select"
        )

    with c2:

        rating = st.slider(
            "Rating",
            1,
            5,
            3,
            key="rating_slider"
        )

    comment = st.text_area(
        "Comment",
        key="comment_box"
    )

    if st.button("Send Feedback"):

        st.success("🔥 Feedback submitted successfully!")

        st.markdown("""
        <style>

        .fire {
            position: fixed;
            bottom: -50px;
            font-size: 40px;
            animation: floatUp 4s linear forwards;
            z-index: 9999;
        }

        .fire:nth-child(1) { left: 10%; }
        .fire:nth-child(2) { left: 30%; }
        .fire:nth-child(3) { left: 50%; }
        .fire:nth-child(4) { left: 70%; }
        .fire:nth-child(5) { left: 90%; }

        @keyframes floatUp {
            0% {
                transform: translateY(0);
                opacity: 1;
            }

            100% {
                transform: translateY(-800px);
                opacity: 0;
            }
        }

        </style>

        <div class="fire">🔥</div>
        <div class="fire">🔥</div>
        <div class="fire">🔥</div>
        <div class="fire">🔥</div>
        <div class="fire">🔥</div>

        """, unsafe_allow_html=True)


# ---------------- TAB 3 ----------------

with tab3:
    st.header("📊 Smart Waste Management")

    
    col1, col2, col3 = st.columns(3)
    
    # Static data for demo purposes (In a real app, these come from a DB)
    total_hostel_students = 200
    committed_students = 142 
    waste_saved_kg = (total_hostel_students - committed_students) * 0.35 # Avg 350g per plate

    with col1:
        st.metric(
            label="Planned Servings",
            value=committed_students,
            delta=f"-{total_hostel_students - committed_students} vs Capacity",
            delta_color="normal"
        )
    
    with col2:
        st.metric(
            label="Food Waste Prevented",
            value=f"{waste_saved_kg:.1f} kg",
            delta="🍃 Eco-Friendly"
        )

    with col3:
        # Your original regression logic simplified
        days = np.array([[1], [2], [3], [4], [5], [6], [7]])
        history = np.array([120, 95, 110, 80, 140, 100, 90])
        model = LinearRegression().fit(days, history)
        prediction = int(model.predict(np.array([[8]]))[0])
        
        st.metric("Predicted for Tomorrow", prediction)

    st.markdown("---")

    st.subheader("🙋 Meal Attendance")
    st.write("Are you dining with us for the next meal? Help the kitchen prepare the right amount!")

    if "commitment" not in st.session_state:
        st.session_state.commitment = "Not Decided"

    # Action Buttons
    c1, c2 = st.columns([1, 4])
    with c1:
        if st.button("✅ I'm Coming"):
            st.session_state.commitment = "Attending"
            st.toast("Status updated: Attending", icon="🍲")
            
        if st.button("❌ Skip Meal"):
            st.session_state.commitment = "Skipping"
            st.toast("Status updated: Skipping", icon="♻️")
    
    with c2:
        if st.session_state.commitment == "Attending":
            st.success(f"**Status:** {st.session_state.username}, your plate is reserved! See you at the mess.")
        elif st.session_state.commitment == "Skipping":
            st.warning(f"**Status:** Thanks for letting us know! You just helped save ~350g of food.")
        else:
            st.info("**Status:** Please select your attendance to help reduce waste.")

    # --- VISUALS ---
    st.markdown("### 📈 Attendance Trends")
    chart_data = pd.DataFrame({
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Attendance": [180, 165, 190, 150, 140, 110, 95]
    })
    st.area_chart(chart_data.set_index("Day"))
# ---------------- TAB 4 ----------------

with tab4:
    st.header("📡 Live Mess Density")
    st.write("Real-time crowd tracking based on active device pings.")

    
    live_pings = 118  
    max_capacity = 150
    occupancy_rate = (live_pings / max_capacity) * 100


    if occupancy_rate < 40:
        status_msg = "Low Crowd - Direct Entry 🟢"
        wait_est = "1-3 mins"
        color = "green"
    elif occupancy_rate < 80:
        status_msg = "Moderate Crowd - Moving 🟡"
        wait_est = "7-10 mins"
        color = "#FFD93D"
    else:
        status_msg = "High Crowd - Busy 🔴"
        wait_est = "18-22 mins"
        color = "#FF4B4B"


    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"""
            <div style="background-color:rgba(255,255,255,0.05); padding:20px; border-radius:15px; border-left: 10px solid {color};">
                <h3 style="margin:0;">{status_msg}</h3>
                <p style="font-size:18px; margin-top:10px;">Occupancy: <b>{int(occupancy_rate)}%</b></p>
            </div>
        """, unsafe_allow_html=True)
        
        st.write("") # Spacer
        st.progress(live_pings / max_capacity)

    with col2:
        st.metric("Estimated Wait", wait_est, delta="-2 mins" if occupancy_rate < 50 else "+5 mins")
        st.metric("Active Devices", f"{live_pings}")

    st.markdown("---")

    # Interactive Component
    st.subheader("📍 Manual Check-in")
    st.write("Help calibrate our sensors! Are you currently at the mess?")
    
    if st.button("I'm here! 🙋"):
        
        st.success("Thanks! Your ping helps make the wait-time more accurate for others.")

    # Visualization of the Day's Rush
    st.subheader("📊 Typical Hourly Rush")
    rush_data = pd.DataFrame({
        "Hour": ["7AM", "8AM", "9AM", "12PM", "1PM", "2PM", "7PM", "8PM", "9PM"],
        "Crowd Level": [20, 85, 40, 30, 95, 60, 40, 100, 50]
    })
    st.line_chart(rush_data.set_index("Hour"))
    st.caption("Average crowd density over the last 7 days.")

# ---------------- FOOTER ----------------

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<div style='text-align:center; color:white;'>

Made with ❤️ by MessPulse Team • 2026

</div>
""", unsafe_allow_html=True)