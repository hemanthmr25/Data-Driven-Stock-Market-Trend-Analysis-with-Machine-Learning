import streamlit as st
from auth import register_user, login_user
from analysis import load_data, add_indicators, detect_market_phase
from ml_model import train_predict_model
from database import c, conn
from datetime import datetime

st.set_page_config(
    page_title="Intelligent Stock Market Analytics",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- AUTH PAGE ----------------
if not st.session_state.logged_in:
    st.title("🔐 Secure Login & Registration")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            if login_user(email, password):
                st.session_state.logged_in = True
                st.session_state.email = email
                st.success("Login successful")
            else:
                st.error("Invalid credentials")

    with col2:
        if st.button("Register"):
            if register_user(email, password):
                st.success("Registration successful. Please login.")
            else:
                st.error("User already exists")

    st.stop()

# ---------------- MAIN APP ----------------
st.title("📈 Intelligent Stock Market Analytics Platform")
st.write("Using **NIFTY Historical Data** for analysis")

df = load_data()
df = add_indicators(df)

# ---------------- PAST PERFORMANCE ----------------
st.subheader("📊 Past Performance Analysis")
st.line_chart(
    df.set_index("Date")[["Close", "MA50", "MA200"]]
)

# ---------------- MARKET PHASE ----------------
phase = detect_market_phase(df)
st.info(f"📌 Current Market Phase: **{phase}**")

# ---------------- ML FUTURE TREND ----------------
st.subheader("🤖 Future Trend Prediction (ML Demo)")
predicted_price = train_predict_model(df)
st.metric("Predicted Near-Term Price", round(predicted_price, 2))

# ---------------- SUGGESTION ENGINE ----------------
if "Uptrend" in phase:
    suggestion = "BUY / HOLD"
    reason = "Positive trend with strong moving average support"
else:
    suggestion = "AVOID / WAIT"
    reason = "Weak or bearish trend with higher downside risk"

st.subheader("✅ Investment Suggestion")
st.success(suggestion)
st.write("📌 Reason:", reason)

# ---------------- SAVE USER HISTORY ----------------
c.execute(
    "INSERT INTO history VALUES (?,?,?,?)",
    (
        st.session_state.email,
        "NIFTY",
        suggestion,
        str(datetime.now())
    )
)
conn.commit()

# ---------------- OPTIONAL POPUP ----------------
with st.expander("📘 Learn Market Basics"):
    st.write("""
    • **Uptrend**: Higher highs and higher lows  
    • **Downtrend**: Lower highs and lower lows  
    • **Accumulation**: Sideways movement before breakout  
    • **Moving Averages** help identify long-term trends
    """)

st.caption("⚠️ Educational purpose only. Not financial advice.")
