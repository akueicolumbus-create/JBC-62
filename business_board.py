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
    "Barrier":["High taxation","SSP depreciation","High fuel prices",
               "Poor road conditions","Lack of supplies","Checkpoint costs",
               "Limited transport","Low purchasing power","Lack of finance",
               "Insecurity"],
    "Share of traders (%)":[62,55,51,42,36,35,34,31,26,22]
})
fig1 = px.bar(pain, x="Share of traders (%)", y="Barrier", orientation="h",
              title="Traders reporting each barrier (%) — JMMI June 2026",
              text="Share of traders (%)")
fig1.update_traces(textposition="outside")
fig1.update_layout(yaxis={"categoryorder":"total ascending"}, height=420)
st.plotly_chart(fig1, use_container_width=True)
st.markdown("**Read it as:** tax, a sliding SSP and fuel are the top three squeezes — not bad luck, but costs you can plan around.")

# ============ MODULE 2: SSP vs USD ============
st.header("2. What is your money worth?")

st.markdown(
    "The SSP buys fewer dollars every year. At today's rate your SSP savings "
    "are worth less in dollars than they were — and every slide raises the "
    "SSP price of anything bought in dollars."
)

fx = pd.DataFrame({
    "Year": [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026],
    "SSP per 1 USD": [2.95, 71, 112, 150, 160, 190, 220, 600, 1000, 3200, 4800, 7800]
})
fig2 = px.line(fx, x="Year", y="SSP per 1 USD", markers=True,
               title="SSP per 1 USD, 2015–2026 (annual averages / latest)")
fig2.update_layout(height=380)
st.plotly_chart(fig2, use_container_width=True)

usd_value_2023 = 1000 / 1000
usd_value_now = 1000 / ssp_per_usd
st.metric("What 1,000 SSP buys in dollars today",
          f"${usd_value_now:.2f}",
          f"vs ${usd_value_2023:.2f} in 2023")

# ============ MODULE 3: FUEL ============
st.header("3. Fuel: what moves your costs?")

st.markdown(
    "Fuel is the cost behind transport, generators and delivery. When the "
    "SSP slides, fuel priced in dollars gets dearer in SSP — and every "
    "delivery costs more."
)

fuel = pd.DataFrame({
    "Year": [2022, 2023, 2024, 2025, 2026],
    "Petrol (SSP / litre)": [600, 1100, 3500, 9000, 25000]
})
fig3 = px.bar(fuel, x="Year", y="Petrol (SSP / litre)",
              title="Petrol price (SSP / litre) — WFP market monitor")
fig3.update_layout(height=380)
st.plotly_chart(fig3, use_container_width=True)

litres = monthly_opex / fuel_price if fuel_price > 0 else 0
st.metric("Your monthly opex buys this much petrol",
          f"{litres:,.0f} litres", f"at {fuel_price:,.0f} SSP / litre")

# ============ MODULE 4: FUEL AND SHOP COSTS ============
st.header("4. Fuel cost, in plain numbers")

st.markdown(
    "Put your own figures in the sidebar and see how much of your monthly "
    "shop cost is really fuel — the part that moves when the SSP or the "
    "pump price moves."
)

c1, c2 = st.columns(2)
with c1:
    litres_per_month = st.number_input(
        "Petrol you use per month (litres)", min_value=0.0, max_value=100000.0,
        value=40.0, step=5.0
    )
with c2:
    other_monthly = st.number_input(
        "Other monthly costs (SSP)", min_value=0.0, max_value=50_000_000.0,
        value=300_000.0, step=50_000.0
    )

fuel_monthly = litres_per_month * fuel_price
total_monthly = fuel_monthly + other_monthly
fuel_share = (fuel_monthly / total_monthly * 100) if total_monthly > 0 else 0

m1, m2, m3 = st.columns(3)
m1.metric("Fuel cost / month", f"{fuel_monthly:,.0f} SSP")
m2.metric("Total cost / month", f"{total_monthly:,.0f} SSP")
m3.metric("Fuel share of costs", f"{fuel_share:.1f}%")

# ============ MODULE 5: YOUR MONTH IN SSP ============
st.header("5. Your month, in one picture")

st.markdown(
    "Your shop's monthly cost, split between fuel and everything else — "
    "using the figures in the sidebar."
)

fig5 = go.Figure(data=[go.Pie(
    labels=["Fuel", "Other costs"],
    values=[fuel_monthly, other_monthly],
    hole=0.4,
)])
fig5.update_layout(height=360, title="Monthly costs: fuel vs everything else")
st.plotly_chart(fig5, use_container_width=True)

# ============ MODULE 6: WHAT WOULD NEED TO CHANGE? ============
st.header("6. What would need to change?")

st.markdown(
    "Three levers, three questions — the same three costs from Section 1, "
    "turned into choices you can actually make."
)

s1, s2, s3 = st.columns(3)

with s1:
    st.subheader("🏷️ High taxation")
    st.markdown(
        "**Question:** what is one tax, fee or checkpoint cost you could "
        "challenge, share or plan around this month?"
    )
    st.markdown("*Try:* keep a receipt book for every payment; ask your traders' association what others pay.")

with s2:
    st.subheader("💵 SSP depreciation")
    st.markdown(
        "**Question:** what is one thing you could buy, price or save in "
        "dollars — or sell faster — before the next slide?"
    )
    st.markdown("*Try:* price in dollars where you can; restock in smaller, faster turns.")

with s3:
    st.subheader("⛽ High fuel prices")
    st.markdown(
        "**Question:** what is one delivery, trip or generator hour you "
        "could cut or share this week?"
    )
    st.markdown("*Try:* combine deliveries with a neighbour; run the generator only at peak hours.")

st.markdown(
    "**Bottom line:** you cannot fix the exchange rate. You can decide what "
    "you charge, what you stock, and which costs you cut first."
)

# ============ PRICE SETTER: KEEP YOUR MARGIN ============
st.header("7. What should you charge?")

st.markdown(
    "You buy in dollars and sell in pounds. Set your cost and the profit you "
    "want on top — the board gives you today's price, and the price that keeps "
    "the same profit if SSP slides again."
)

p1, p2, p3 = st.columns(3)

with p1:
    buy_usd = st.number_input(
        "What you pay for one unit (USD)",
        min_value=0.5, max_value=100000.0, value=10.0, step=0.5,
        key="price_buy_usd",
    )
with p2:
    markup = st.slider(
        "Your profit on top of cost (%)", 0, 100, 30, key="price_markup",
    ) / 100
with p3:
    slide = st.slider(
        "If SSP slides another (%)", 0, 25, 5, key="price_slide",
    ) / 100

price_today = buy_usd * ssp_per_usd * (1 + markup)
future_rate = ssp_per_usd * (1 + slide)
price_after_slide = buy_usd * future_rate * (1 + markup)

# If the price stands still while SSP slides, the slide comes out of profit
profit_intended_usd = buy_usd * markup
usd_back_at_old_price = price_today / future_rate if future_rate > 0 else 0
profit_lost_usd = profit_intended_usd - (usd_back_at_old_price - buy_usd)

r1, r2, r3 = st.columns(3)
r1.metric("Charge today", f"{price_today:,.0f} SSP")
r2.metric(f"Charge if SSP slides {slide*100:.0f}%", f"{price_after_slide:,.0f} SSP",
          f"+{price_after_slide - price_today:,.0f} SSP")
r3.metric("Profit lost per unit if you don't reprice",
          f"${profit_lost_usd:,.2f}" if profit_lost_usd > 0 else "$0.00")

st.caption(
    "Standing still is a price cut in dollars: at the slid rate, today's SSP price "
    "buys back fewer dollars than you paid. Repricing is not greed — it is keeping "
    "the same profit you already earned. Illustrative; use your own cost and margin."
)

# ============ SECTION 7b: HOW MUCH VOLUME CAN YOU AFFORD TO LOSE? ============
st.subheader("7b. The volume threshold: when does standing still win?")

st.markdown(
    "Repricing protects your dollar profit **per unit** — but only if customers keep buying. "
    "This finds the point where losing customers costs you more than the margin you protected."
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    vt_cost = st.number_input("Unit cost (USD)", 0.5, 10000.0, 10.0, 0.5, key="vt_cost")
with c2:
    vt_markup = st.number_input("Markup on cost (%)", 1.0, 200.0, 30.0, 1.0, key="vt_markup")
with c3:
    vt_rate = st.number_input("Today's rate (SSP/USD)", 1000.0, 50000.0, 7800.0, 100.0, key="vt_rate")
with c4:
    vt_slide = st.number_input("SSP slide before restock (%)", 0.0, 100.0, 5.0, 0.5, key="vt_slide")

# Core math
profit_now = vt_cost * vt_markup / 100                     # $3.00 at defaults
price_now = (vt_cost + profit_now) * vt_rate               # 101,400 SSP
rate_after = vt_rate * (1 + vt_slide / 100)                # 8,190
profit_if_still = price_now / rate_after - vt_cost         # $2.38 realized
loss_per_unit = profit_now - profit_if_still               # $0.62
threshold = loss_per_unit / profit_now if profit_now > 0 else 0.0

m1, m2, m3 = st.columns(3)
m1.metric("Profit if you reprice", f"${profit_now:.2f} / unit")
m2.metric("Profit if you stand still", f"${profit_if_still:.2f} / unit",
          f"-${loss_per_unit:.2f}")
m3.metric("You can afford to lose up to", f"{threshold*100:.1f}% of volume",
          "before standing still wins")

# Visual: total profit on a 100-unit baseline
import numpy as np
loss_grid = np.linspace(0, 0.40, 41)
reprice_total = 100 * profit_now * (1 - loss_grid)
still_total = np.full_like(loss_grid, 100 * profit_if_still)

fig7b = go.Figure()
fig7b.add_trace(go.Scatter(x=loss_grid*100, y=reprice_total, name="Reprice",
                           line=dict(color="#2E86AB", width=3)))
fig7b.add_trace(go.Scatter(x=loss_grid*100, y=still_total, name="Stand still",
                           line=dict(color="#C0392B", width=3, dash="dash")))
fig7b.add_vline(x=threshold*100, line_dash="dot", line_color="grey",
                annotation_text=f"threshold {threshold*100:.0f}%",
                annotation_position="top")
fig7b.update_layout(
    title="Profit on 100 units: reprice vs. stand still",
    xaxis_title="Volume lost after repricing (%)",
    yaxis_title="Total profit (USD)",
    height=360, hovermode="x unified",
    legend=dict(orientation="h", y=1.12),
)
st.plotly_chart(fig7b, use_container_width=True)

one_in_text = f"1 in {1/threshold:.0f}" if threshold > 0 else "—"
st.markdown(
    f"**The decision rule:** repricing keeps your **${profit_now:.2f}** per unit. "
    f"Standing still keeps only **${profit_if_still:.2f}**. So repricing wins as long as "
    f"you lose **fewer than {threshold*100:.0f} of every 100 customers** — "
    f"about **{one_in_text}**. Beyond that, the price rise has cost you more "
    f"trade than the margin it saved."
)

st.caption(
    f"Defaults: ${vt_cost:.2f} cost, {vt_markup:.0f}% markup on cost, "
    f"{vt_rate:,.0f} SSP/USD, {vt_slide:.1f}% slide → price to hold profit "
    f"{price_now * (1 + vt_slide/100):,.0f} SSP. "
    "Ignores competitor pricing, and assumes customers react only to your price change."
)

# ============ CLOSING ============
st.divider()
st.markdown(
        "**Decision rule:** If fuel is more than a third of your costs, cut trips "
        "before you cut stock. If the SSP slide is eating your margin, reprice "
        "in dollars first — then in SSP."
)
