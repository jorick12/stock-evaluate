import streamlit as st
import numpy as np

st.set_page_config(page_title="Valuation Toolkit", layout="centered")

# Sidebar navigation
page = st.sidebar.selectbox("Choose a page", ["Company Value + ROE Multiples", "Dividend Valuation"])

# ---------------- PAGE 1: Company Value + ROE Multiples ----------------
if page == "Company Value + ROE Multiples":
    st.title("📈 Good Company Valuation + ROE Multiples")

    # Step 1: ROE Input
    st.header("Step 1: Input ROE Data")
    num_years = st.slider("Number of ROE years to input", min_value=1, max_value=10, value=5)
    roe_values = []
    for i in range(num_years):
        roe = st.number_input(
            f"ROE Year {i+1} (%)",
            value=0.000,
            format="%.3f",
            key=f"roe_{i}"
        )
        roe_values.append(roe)

    # Average ROE
    avg_roe = np.mean(roe_values)
    st.write(f"📊 Average ROE: **{avg_roe:.3f}%**")

    # ROE Multiples
    multipliers = [(1 + roe/100) for roe in roe_values]
    compounded_multiple = np.prod(multipliers)
    st.write("📈 Yearly Multipliers:", multipliers)
    st.success(f"✅ Compounded ROE Multiple over {num_years} years: **{compounded_multiple:.4f}**")

    # Step 2: NAV/share Calculation
    st.header("Step 2: Input Balance Sheet Data")
    net_assets = st.number_input("Net Assets (RM)", value=0.000, format="%.3f")
    net_liabilities = st.number_input("Net Liabilities (RM)", value=0.000, format="%.3f")
    total_shares = st.number_input("Total Shares Outstanding", value=1.000, format="%.3f")
    nav_per_share = (net_assets - net_liabilities) / total_shares if total_shares else 0
    st.write(f"💰 NAV per Share: **RM {nav_per_share:.3f}**")

    # Step 3: Expected Return
    st.header("Step 3: Input Expected Rate of Return")
    expected_return = st.number_input("Expected Return (%)", value=10.000, format="%.3f")

    # Step 4: Valuation
    st.header("Step 4: Estimated Value of a Good Company")
    if expected_return != 0:
        estimated_value = (avg_roe / 100) * nav_per_share / (expected_return / 100)
        st.success(f"✅ Estimated Value per Share: **RM {estimated_value:.3f}**")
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
        div = st.number_input(
            f"Dividend Year {i+1} (RM per share)",
            value=0.000,
            format="%.3f",
            key=f"div_{i}"
        )
        dividend_values.append(div)
    avg_dividend = np.mean(dividend_values)
    st.write(f"📊 Average Dividend: **RM {avg_dividend:.3f}**")

    # Step 2: Expected Return
    st.header("Step 2: Input Expected Rate of Return")
    expected_return_div = st.number_input(
        "Expected Return (%)",
        value=10.000,
        format="%.3f",
        key="expected_return_div"
    )

    # Step 3: Dividend Valuation
    st.header("Step 3: Estimated Value Based on Dividends")
    if expected_return_div != 0:
        dividend_value = avg_dividend / (expected_return_div / 100)
        st.success(f"✅ Estimated Value per Share (Dividend Model): **RM {dividend_value:.3f}**")
    else:
        st.error("Expected return cannot be zero.")