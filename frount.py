import streamlit as st
from main import predict_price, get_companies, get_models

st.set_page_config(page_title="Smart Car Analyzer", page_icon="🚗")

st.title("🚗 Smart Car Price Analyzer")

# OPTION
option = st.radio("Choose Option", ["Buy Car 🚗", "Sell Car 💰"])

# COMPANY
companies = get_companies()
company = st.selectbox("Select Company*", ["Select Company"] + companies)

# MODEL
if company != "Select Company":
    models = get_models(company)
else:
    models = []

model_name = st.selectbox("Select Model*", ["Select Model"] + models)

# INPUTS (set default to None-like values)
year = st.number_input("Enter Year*", min_value=1990, max_value=2025, step=1)
kms = st.number_input("Enter KM Driven*", min_value=0, step=1000)

# =========================
# BUTTON
# =========================
if st.button("Analyze"):

    # VALIDATION
    if company == "Select Company":
        st.error("⚠ Please select a company")

    elif model_name == "Select Model":
        st.error("⚠ Please select a model")

    elif year is None or year <= 0:
        st.error("⚠ Please enter a valid year")

    elif kms is None or kms <= 0:
        st.error("⚠ Please enter valid kilometers")

    else:
        price = predict_price(company, model_name, int(year), int(kms))

        # BUY MODE
        if option == "Buy Car 🚗":
            st.subheader("💰 Predicted Price")
            st.success(f"₹ {price}")

            if price < 300000:
                st.success("🔥 Good Deal")
            elif price < 600000:
                st.warning("⚖️ Average Deal")
            else:
                st.error("❌ Expensive")

        # SELL MODE
        else:
            st.subheader("💰 Suggested Selling Price")

            lower = price - 20000
            upper = price + 20000

            st.success(f"₹ {lower} - ₹ {upper}")
            st.info("💡 Tip: Keep price slightly higher for negotiation")