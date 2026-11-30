import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="South Sudan Cost of Living", layout="wide")

st.title("🇸🇸 South Sudan Inflation & Purchasing Power Tracker")
st.caption(
    "Data source: National Bureau of Statistics (NBS) South Sudan. "
    "Monthly CPI, base Aug 2024=100. Some annual figures missing in official tables."
)

# ============ NBS CPI DATA (hardcoded from official table) ============
# Source: NBS CPI page, May 2025 release [citation:1]
cpi_data = pd.DataFrame({
    "Month": ["May 2024", "Dec 2024", "Jan 2025", "Feb 2025", "Mar 2025", "Apr 2025", "May 2025"],
    "Index": [None, 245.23, 204.01, 189.23, 185.39, 189.41, 198.11],
    "Monthly_Change": [17.8, 60.6, -16.8, -7.2, -2.0, 2.2, 4.6],
})

# Sub-item changes for May 2025 [citation:13]
sub_items = pd.DataFrame({
    "Category": ["Transport", "Alcohol & Tobacco", "Recreation", "Clothing/Comm",
                 "Food (non-alc)", "Health", "Personal care"],
    "May_Change": [10.84, 5.06, 3.45, 3.33, -1.96, -0.46, -1.55],
})

# ============ CHART 1: CPI INDEX + MONTHLY CHANGE ============
st.header("1. CPI Trend & Monthly Change")

fig1 = go.Figure()
fig1.add_trace(go.Bar(
    x=cpi_data["Month"], y=cpi_data["Index"],
    name="CPI Index", marker_color="#2E86AB", yaxis="y1"
))
fig1.add_trace(go.Scatter(
    x=cpi_data["Month"], y=cpi_data["Monthly_Change"],
    name="Monthly Change (%)", mode="lines+markers",
    marker_color="#E67E22", yaxis="y2", line=dict(width=3)
))
fig1.update_layout(
    yaxis=dict(title="CPI Index (Aug 2024=100)", side="left"),
    yaxis2=dict(title="Monthly Change (%)", overlaying="y", side="right"),
    height=420, hovermode="x unified",
    legend=dict(orientation="h", y=1.1)
)
st.plotly_chart(fig1, use_container_width=True)
st.caption(
    "Note: Dec 2024 monthly change was 60.6% — an outlier driven by exchange rate and fiscal pressures. "
    "Index values for May 2024 not shown in NBS table. Annual change column was blank for most months."
)

# ============ CHART 2: SUB-ITEM BREAKDOWN (MAY 2025) ============
st.header("2. What got more expensive in May 2025?")

colors = ["#C0392B" if x > 0 else "#27AE60" for x in sub_items["May_Change"]]
fig2 = go.Figure(go.Bar(
    x=sub_items["Category"], y=sub_items["May_Change"],
    marker_color=colors, text=sub_items["May_Change"].apply(lambda x: f"{x:+.2f}%"),
    textposition="outside"
))
fig2.update_layout(
    yaxis_title="Monthly Change (%)", height=380,
    xaxis_tickangle=-30
)
st.plotly_chart(fig2, use_container_width=True)
st.caption(
    "May 2025: Transport surged (+10.84%) while food fell (-1.96%). "
    "Source: NBS CPI May 2025 release."
)

# ============ DECISION TOOL: PURCHASING POWER CALCULATOR ============
st.header("3. What does this mean for your money?")

col1, col2 = st.columns([1, 2])

with col1:
    monthly_budget = st.number_input(
        "Your monthly household spending (SSP)",
        min_value=1000, max_value=10_000_000, value=465_000, step=25_000
    )
    latest_monthly = cpi_data["Monthly_Change"].iloc[-1] / 100  # May 2025
    extra_needed = monthly_budget * latest_monthly
    new_total = monthly_budget + extra_needed

with col2:
    st.metric(
        "To buy the SAME basket as last month, you now need:",
        f"{new_total:,.0f} SSP",
        f"+{extra_needed:,.0f} SSP ({latest_monthly*100:.1f}%)"
    )
    st.caption(
        f"Based on NBS May 2025 monthly change of {latest_monthly*100:.1f}%. "
        "This is an approximation: your actual basket may differ."
    )

st.info(
    "**Reality check:** Food prices fell slightly in May, but transport and other costs rose. "
    "If your budget is tight, the 'average' inflation number may understate your personal experience."
)

# ============ CONTEXT: ANNUAL INFLATION (EAC DATA) ============
st.header("4. Context: South Sudan's inflation is extreme")

st.markdown(
    """
    According to EAC data, South Sudan's annual headline inflation peaked at **331.2%** in
    February 2025, then fell to **106.7%** by September 2025 [citation:11].

    For comparison, most East African peers were in single digits or low double digits
    during the same period. This is the environment your customers, and your shop, operate in.
    """
)

# ============ FOOTER ============
st.divider()
st.markdown(
    """
    > **For your portfolio:** This tool uses official NBS data to answer a question every
    > South Sudanese household faces: "How much more do I need this month?"
    > It is not a forecast — it is a transparent calculation from published figures.
    """
)
st.caption(
    "Data: NBS South Sudan CPI (May 2025), EAC HCPI Bulletin. "
    "Built by JBC-62. Update data when new NBS releases are published."
)
