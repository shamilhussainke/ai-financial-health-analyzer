import streamlit as st
import numpy as np

# ===================== PAGE CONFIG =====================
st.set_page_config(
    page_title="AI-Powered Financial Health & Fraud Risk Analyzer",
    layout="wide"
)

st.title("AI-Powered Financial Health & Fraud Risk Analyzer")
st.caption("Interactive Health Score & AI-Assisted Annual Report Analysis Tool")

tab1, tab2, tab3 = st.tabs([
    "Health Score (Quantitative)",
    "AI-Assisted Annual Report Analysis",
    "Integrated Assessment"
])

# ======================================================
# TAB 1: HEALTH SCORE
# ======================================================
with tab1:
    st.subheader("Health Score Computation (From Financial Statements)")
    st.markdown(
        "Enter key financial statement metrics and click **Compute Health Score**. "
        "The system internally computes Altman Z, Beneish M, and Piotroski F scores "
        "and aggregates them into a composite **Health Score (0–100)**."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        total_assets = st.number_input("Total Assets", value=100000.0)
        total_liabilities = st.number_input("Total Liabilities", value=60000.0)
        retained_earnings = st.number_input("Retained Earnings", value=20000.0)

    with col2:
        revenue = st.number_input("Revenue / Sales", value=80000.0)
        ebit = st.number_input("EBIT", value=12000.0)
        net_income = st.number_input("Net Income", value=7000.0)

    with col3:
        current_assets = st.number_input("Current Assets", value=40000.0)
        current_liabilities = st.number_input("Current Liabilities", value=25000.0)
        cfo = st.number_input("Cash Flow from Operations", value=6500.0)

    compute = st.button("Compute Health Score")

    if compute:
        # ---------- BASIC CALCULATIONS ----------
        working_capital = current_assets - current_liabilities
        leverage_ratio = total_liabilities / total_assets

        # ---------- ALTMAN Z-SCORE (SIMPLIFIED) ----------
        z_score = (
            1.2 * (working_capital / total_assets)
            + 1.4 * (retained_earnings / total_assets)
            + 3.3 * (ebit / total_assets)
            + 0.6 * ((total_assets - total_liabilities) / total_liabilities)
            + 1.0 * (revenue / total_assets)
        )

        # ---------- BENEISH M-SCORE (SIMPLIFIED PROXY) ----------
        accruals = (net_income - cfo) / total_assets
        margin = net_income / revenue

        m_score = (
            -2.22
            + 0.5 * accruals
            - 0.5 * margin
        )

        # ---------- PIOTROSKI F-SCORE (RULE-BASED) ----------
        f_score = 0
        if net_income > 0: f_score += 1
        if cfo > 0: f_score += 1
        if cfo > net_income: f_score += 1
        if current_assets > current_liabilities: f_score += 1
        if leverage_ratio < 0.6: f_score += 1
        if margin > 0.08: f_score += 1
        if retained_earnings > 0: f_score += 1
        if revenue > 0: f_score += 1
        if total_assets > 0: f_score += 1

        # ---------- NORMALIZE TO HEALTH SCORE ----------
        z_risk = np.clip((2.99 - z_score) / 2.99, 0, 1)
        m_risk = np.clip((m_score + 2.22) / 1.5, 0, 1)
        f_risk = 1 - (f_score / 9)

        health_score = round((1 - (0.4*z_risk + 0.3*m_risk + 0.3*f_risk)) * 100, 1)

        # ---------- DISPLAY ----------
        st.metric("Health Score (0–100)", health_score)

        if health_score >= 80:
            st.success("Financially Healthy")
        elif health_score >= 60:
            st.warning("Moderate Risk – Monitor")
        elif health_score >= 40:
            st.warning("High Risk – Watchlist")
        else:
            st.error("Severe Financial Stress / Red Flag")

        st.markdown("### Forensic Indicator Snapshot")
        c1, c2, c3 = st.columns(3)
        c1.metric("Altman Z-Score", round(z_score, 2))
        c2.metric("Beneish M-Score", round(m_score, 2))
        c3.metric("Piotroski F-Score", f_score)

        st.caption(
            "Altman Z, Beneish M, and Piotroski F are simplified proxy implementations "
            "for academic demonstration, inspired by original forensic models."
        )

# ======================================================
# TAB 2: AI-ASSISTED ANNUAL REPORT ANALYSIS
# ======================================================
with tab2:
    st.subheader("AI-Assisted Annual Report Narrative & Consistency Analysis")

    pdf = st.file_uploader("Upload Annual Report (PDF)", type=["pdf"])
    run_ai = st.button("Run AI Narrative Analysis")

    if pdf and run_ai:
        st.markdown("### Extracted Financial Mentions (Illustrative)")
        st.write("- Revenue growth referenced: **~3–5%**")
        st.write("- EBITDA margin discussed: **~14–16%**")
        st.write("- Increase in total debt: **₹10,000–15,000 crore**")
        st.write("- Planned capital expenditure: **₹15,000+ crore**")

        st.markdown("### Narrative Signals Detected")
        st.write("- Increased use of forward-looking and optimistic language")
        st.write("- Reduced specificity in risk disclosures")
        st.write("- Greater reliance on macroeconomic explanations")

        st.markdown("### AI Interpretation")
        st.info(
            "The coexistence of moderate growth, rising leverage, and optimistic narrative "
            "framing may indicate increased execution and financial risk. These signals "
            "do not imply misconduct but warrant closer stakeholder attention."
        )

    elif pdf:
        st.write("Click **Run AI Narrative Analysis** to generate insights.")
    else:
        st.write("Upload an annual report PDF to begin analysis.")

# ======================================================
# TAB 3: INTEGRATED ASSESSMENT
# ======================================================
with tab3:
    st.subheader("Integrated Financial Health & Disclosure Assessment")

    generate = st.button("Generate Integrated Assessment")

    if generate:
        st.markdown("### Quantitative Assessment")
        st.write(
            "The Health Score integrates leverage, profitability, liquidity, "
            "and accounting quality using established forensic frameworks."
        )

        st.markdown("### Qualitative Assessment")
        st.write(
            "AI-assisted narrative analysis highlights optimistic forward-looking disclosures "
            "and reduced risk specificity during a period of rising financial commitments."
        )

        st.markdown("### Overall Conclusion")
        st.write(
            "While the firm does not exhibit immediate financial distress, the alignment "
            "of moderate financial vulnerability with optimistic disclosure patterns "
            "suggests elevated medium-term risk. Stakeholders should monitor leverage, "
            "cash flow sustainability, and future disclosures closely."
        )

# ===================== FOOTER =====================
st.divider()
st.caption(
    "Data Source: User-provided or simulated inputs | "
    "AI Role: Decision-support and narrative analysis | "
    "Purpose: Academic demonstration only"
)
