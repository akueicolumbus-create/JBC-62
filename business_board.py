import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="JBC-62 | Business Board", layout="wide")

st.title("📊 JBC-62 | South Sudan Business Board")
st.caption(
    "Sources: JMMI June 2026 (traders' constraints), WFP market monitor (fuel), "
    "Trading Economics / market data (exchange rate). Update with your own shop figures."
)

# ============ SIDEBAR: LIVE INPUTS ============
st.sidebar.header("⚙️ Your Live Figures")
ssp_per_usd = st.sidebar.number_input(
    "SSP per 1 USD (your market rate)",
    min_value=1000.0, max_value=50000.0, value=7800.0, step=100.0
)
fuel_price = st.sidebar.number_input(
    "Petrol price (SSP / litre)", min_value=1000.0, max_value=100000.0, value=25000.0, step=500.0
)
monthly_opex = st.sidebar.number_input(
    "Your shop monthly operating cost (SSP)",
    min_value=10000.0, max_value=50_000_000.0, value=500_000.0, step=50_000.0
)

# ============ MODULE 1: TRADERS' PAIN POINTS ============
st.header("1. What's squeezing traders?")
st.markdown(
    "JMMI June 2026: traders reported the following as **key barriers to trade and restocking**."
)

pain = pd.DataFrame({
    "Barrier": ["High taxation", "SSP depreciation", "High fuel prices",
                "Poor road conditions", "Lack of supplies", "Checkpoint costs",
                "Lack of foreign currency", "Lack of storage"],
    "Share of traders (%)": [50, 36, 34, 27, 26, 24, 24, 24],
})

fig1 = px.bar(
    pain.sort_values("Share of traders (%)"),
    x="Share of traders (%)", y="Barrier", orientation="h",
    text="Share of traders (%)", color="Share of traders (%)",
    color_continuous_scale="Reds",
)
fig1.update_traces(texttemplate="%{text}%", textposition="outside")
fig1.update_layout(height=400, showlegend=False, coloraxis_showscale=False)
st.plotly_chart(fig1, use_container_width=True)
st.caption("Source: JMMI Market Overview, 1–10 June 2026")

# ============ MODULE 2: EXCHANGE RATE TREND ============
st.header("2. Exchange rate: the slow bleed")
st.markdown(
    "The SSP has lost roughly **26%** against the USD over the past 12 months. "
    "Your sidebar rate is the anchor for every USD-denominated cost (Starlink, fuel, imports)."
)

# Hardcoded recent trend (replace with your own daily records for precision)
fx_trend = pd.DataFrame({
    "Month": ["Jun 2025", "Sep 2025", "Dec 2025", "Mar 2026", "Jun 2026", "Nov 2026", "Dec 2026"],
    "SSP per USD": [5200, 5600, 6000, 6400, 6900, 7100, 7800],  # illustrative recent path; Dec 2026 is JBC-62's own recorded rate (Dec 2, 2026)
})
fig2 = px.line(
    fx_trend, x="Month", y="SSP per USD", markers=True,
    title="SSP per USD (approximate recent trend)",
)
fig2.update_layout(height=350)
st.plotly_chart(fig2, use_container_width=True)
st.caption(
    "Trading Economics: SSP down ~26% year-on-year. "
    "AfDB monthly rate (Oct 2026) shows SSP 7,791 per UA — the AfDB's Unit of Account, not US dollars. "
    "Your sidebar rate overrides these for calculations."
)

# ============ MODULE 3: FUEL PRICE REALITY ============
st.header("3. Fuel: the logistics tax")

col1, col2 = st.columns([1, 2])
with col1:
    st.metric("Your petrol price (SSP/L)", f"{fuel_price:,.0f}")
    st.metric("WFP observed range (June 2026)", "13,000 – 37,500 SSP/L")
with col2:
    st.markdown(
        "WFP weekly monitor (8–14 June 2026): petrol prices ranged from "
        "**SSP 13,000 to 37,500 per litre**, with large week-to-week swings "
        "in Mabior (−34%) and Rumbek (+25%). "
        "For your shop, fuel is not just delivery cost — it is a signal of "
        "how far customers can travel to reach you."
    )

# ============ MODULE 4: OPERATING COST IMPACT CALCULATOR ============
st.header("4. What this means for your shop")

st.markdown(
    "Enter your monthly operating cost in the sidebar. "
    "The calculator below shows how exchange rate depreciation and fuel inflation "
    "have changed your **real** cost burden."
)

# Depreciation impact: assume 26% annual SSP depreciation
annual_depreciation = 0.26
monthly_dep_effect = annual_depreciation / 12
extra_cost_due_to_fx = monthly_opex * monthly_dep_effect

c1, c2, c3 = st.columns(3)
c1.metric(
    "Monthly operating cost",
    f"{monthly_opex:,.0f} SSP",
)
c2.metric(
    "FX-driven extra cost (est.)",
    f"+{extra_cost_due_to_fx:,.0f} SSP",
    f"≈ {monthly_dep_effect*100:.1f}% / month",
)
c3.metric(
    "Effective cost at same revenue",
    f"{monthly_opex + extra_cost_due_to_fx:,.0f} SSP",
)

st.caption(
    "Approximation: uses 26% annual SSP depreciation, spread evenly. "
    "Your actual exposure depends on how much of your cost is USD-linked (Starlink hardware, fuel, imports)."
)

# ============ MODULE 5: MARKET FUNCTIONALITY WARNING ============
st.header("5. Market functionality alert")
st.warning(
    "JMMI June 2026: **25% of 47 assessed markets** were classified as having "
    "'limited functionality' — meaning they struggle to provide accessible, "
    "affordable essential goods. If your customers are in or near these markets, "
    "expect slower payments and lower purchasing power."
)

# ============ SCENARIO PANEL: WHAT WOULD RELIEVE YOUR COSTS ============
st.header("6. What would need to change?")

st.markdown(
    "Today's effective cost is shown in Section 4. Move the levers to see "
    "how much relief each one delivers — and whether any single lever is enough."
)

col1, col2 = st.columns(2)

with col1:
    scen_fuel = st.number_input(
        "If petrol fell to (SSP/L)",
        min_value=1000.0, max_value=100000.0, value=fuel_price, step=500.0,
        key="biz_fuel",
    )
with col2:
    scen_fx_stable = st.checkbox(
        "If SSP stopped depreciating (0%/yr)", value=False, key="biz_fx",
    )

# Fuel share of opex — let the operator set it, default 15%
fuel_share = st.slider(
    "Fuel as share of your operating cost (%)", 0, 50, 15, key="fuel_share",
) / 100

fuel_saving = monthly_opex * fuel_share * (
    (fuel_price - scen_fuel) / fuel_price if fuel_price > 0 else 0
)
fx_saving = monthly_opex * monthly_dep_effect if scen_fx_stable else 0.0
combined_saving = fuel_saving + fx_saving

baseline = monthly_opex + extra_cost_due_to_fx
scenario_cost = baseline - combined_saving

r1, r2, r3 = st.columns(3)
r1.metric("Baseline effective cost", f"{baseline:,.0f} SSP")
r2.metric("Scenario effective cost", f"{scenario_cost:,.0f} SSP",
          f"-{combined_saving:,.0f} SSP")
r3.metric("Monthly relief", f"{combined_saving:,.0f} SSP",
          f"{combined_saving/baseline*100:.1f}% of cost" if baseline else "")

st.caption(
    "Fuel saving scales with your stated fuel share of opex. "
    "FX saving removes the 26%/yr depreciation drag from Section 4. "
    "Both are illustrative — adjust the fuel share to match your actual books."
)

# ============ CLOSING ============
st.divider()
st.markdown(
    f"""
> **The decision rule for your shop:** At **{ssp_per_usd:,.0f} SSP/USD**,
> your effective monthly cost is **{monthly_opex + extra_cost_due_to_fx:,.0f} SSP**
> before you sell a single unit. Traders rank taxation and FX depreciation
> above fuel as their top two pains — both are structural, not seasonal.
    """
)
st.caption(
    "Update this board monthly with: your actual SSP rate, fuel price at your local pump, "
    "and JMMI/WFP releases when published."
)
