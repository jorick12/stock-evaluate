import streamlit as st
import numpy as np

st.set_page_config(page_title="Valuation Toolkit", layout="centered")

# Sidebar navigation
page = st.sidebar.selectbox("Choose a page", ["Company Value", "Dividend Valuation", "ROE Multiples"])

# ---------------- PAGE 1: Company Value ----------------
if page == "Company Value":
    st.title("📈 Good Company Valuation Calculator")

    # Step 1: ROE Input
    st.header("Step 1: Input ROE Data")
    num_years = st.slider("Number of ROE years to input", min_value=1, max_value=10, value=5)
    roe_values = []
    for i in range(num_years):
        roe = st.number_input(f"ROE Year {i+1} (%)", value=0.0, key=f"roe_{i}")
        roe_values.append(roe)
    avg_roe = np.mean(roe_values)
    st.write(f"📊 Average ROE: **{avg_roe:.2f}%**")

    # Step 2: NAV/share Calculation
    st.header("Step 2: Input Balance Sheet Data")
    net_assets = st.number_input("Net Assets (RM)", value=0.0)
    net_liabilities = st.number_input("Net Liabilities (RM)", value=0.0)
    total_shares = st.number_input("Total Shares Outstanding", value=1.0)
    nav_per_share = (net_assets - net_liabilities) / total_shares if total_shares else 0
    st.write(f"💰 NAV per Share: **RM {nav_per_share:.2f}**")

    # Step 3: Expected Return
    st.header("Step 3: Input Expected Rate of Return")
    expected_return = st.number_input("Expected Return (%)", value=10.0)

    # Step 4: Valuation
    st.header("Step 4: Estimated Value of a Good Company")
    if expected_return != 0:
        estimated_value = (avg_roe / 100) * nav_per_share / (expected_return / 100)
        st.success(f"✅ Estimated Value per Share: **RM {estimated_value:.2f}**")
    else:
        st.error("Expected return cannot be zero.")

# ---------------- PAGE 2: Dividend Valuation ----------------
elif page == "Dividend Valuation":
    st.title("💵 Dividend Valuation Calculator")

    # Step 1: Dividend Input
    st.header("Step 1: Input Dividend Data")
    num_years_div = st.slider("Number of dividend years to input", min_value=1, max_value=10, value=5)
    dividend_values = []
    for i in range(num_years_div):
        div = st.number_input(f"Dividend Year {i+1} (RM per share)", value=0.0, key=f"div_{i}")
        dividend_values.append(div)
    avg_dividend = np.mean(dividend_values)
    st.write(f"📊 Average Dividend: **RM {avg_dividend:.2f}**")

    # Step 2: Expected Return
    st.header("Step 2: Input Expected Rate of Return")
    expected_return_div = st.number_input("Expected Return (%)", value=10.0, key="expected_return_div")

    # Step 3: Dividend Valuation
    st.header("Step 3: Estimated Value Based on Dividends")
    if expected_return_div != 0:
        dividend_value = avg_dividend / (expected_return_div / 100)
        st.success(f"✅ Estimated Value per Share (Dividend Model): **RM {dividend_value:.2f}**")
    else:
        st.error("Expected return cannot be zero.")
# ---------------- PAGE 3: ROE Multiples ----------------
if page == "ROE Multiples":
    st.title("📊 ROE Multiples Calculator")

    # Step 1: Input ROE values
    st.header("Step 1: Input ROE Data")
    num_years_mult = st.slider("Number of ROE years to input", min_value=1, max_value=10, value=5)
    roe_values_mult = []
    for i in range(num_years_mult):
        roe = st.number_input(f"ROE Year {i+1} (%)", value=0.0, key=f"roe_mult_{i}")
        roe_values_mult.append(roe)

    # Step 2: Convert to multipliers
    multipliers = [(1 + roe/100) for roe in roe_values_mult]

    # Step 3: Calculate compounded multiple
    compounded_multiple = np.prod(multipliers)

    st.write("📈 Multipliers per year:", multipliers)
    st.success(f"✅ Compounded ROE Multiple over {num_years_mult} years: **{compounded_multiple:.4f}**")

