
import streamlit as st
import os
try:
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

from src.spam_detector import detect_spam


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Spam Detector",
    page_icon="🛡️",
    layout="centered"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.main {
    background-color: #f8f9fc;
}

.title {
    text-align: center;
    color: #4338ca;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #f1f5f9;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="title">🛡️ AI Spam Detector</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze suspicious emails and SMS messages using Gemini AI'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# --------------------------------
# USER INPUT
# --------------------------------

st.subheader("Enter your message")

message = st.text_area(
    "Paste your email or SMS here:",
    height=180,
    placeholder="Example: Congratulations! You won a free gift..."
)


# --------------------------------
# DETECTION BUTTON
# --------------------------------

if st.button("🔍 Check Message", use_container_width=True):

    if not message.strip():

        st.warning("Please enter a message first.")

    else:

        try:

            with st.spinner("Gemini is analyzing your message..."):

                result = detect_spam(message)

            classification = result.get(
                "classification", "Unknown"
            )

            risk_level = result.get(
                "risk_level", "Unknown"
            )

            reason = result.get(
                "reason", "No explanation available."
            )

            suspicious_signs = result.get(
                "suspicious_signs", []
            )

            suggestion = result.get(
                "suggestion", "Use caution."
            )

            # -------------------------
            # DISPLAY CLASSIFICATION
            # -------------------------

            st.divider()

            st.subheader("Analysis Result")

            if classification.lower() == "spam":

                st.error("🚨 SPAM MESSAGE")

            elif classification.lower() == "not spam":

                st.success("✅ NOT SPAM")

            else:

                st.warning("⚠️ UNABLE TO CLASSIFY")

            # -------------------------
            # DISPLAY RISK LEVEL
            # -------------------------

            st.metric(
                label="Risk Level",
                value=risk_level
            )

            # -------------------------
            # DISPLAY REASON
            # -------------------------

            st.subheader("Why this result?")

            st.write(reason)

            # -------------------------
            # SUSPICIOUS SIGNS
            # -------------------------

            st.subheader("Suspicious Signs")

            if suspicious_signs:

                for sign in suspicious_signs:

                    st.write(f"• {sign}")

            else:

                st.write("No specific suspicious signs identified.")

            # -------------------------
            # SAFETY SUGGESTION
            # -------------------------

            st.subheader("Safety Recommendation")

            st.info(suggestion)

            st.caption(
                "AI-generated assessment. This is not a "
                "guaranteed spam verdict or a link security scan."
            )

        except Exception as e:

            st.error(f"Something went wrong: {e}")
