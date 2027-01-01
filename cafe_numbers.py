import streamlit as st

st.set_page_config(page_title="JBC-62 Internet Cafe — Weekly Numbers", layout="centered")

st.title("📋 JBC-62 Internet Cafe — Weekly Numbers")
st.caption("Munuki Block C, Juba — Location 1. Fill in each day. Totals work themselves out.")
st.caption(
    "⚠️ This app saves nothing. When you close it, the numbers are gone. "
    "On Saturday night, copy the summary at the bottom and send it — "
    "the record lives in the Weekly Numbers file."
)

week_start = st.date_input("Week starting (Monday)")

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

tot_customers = 0
tot_browsing = 0
tot_printing = 0
tot_fuel = 0
tot_other = 0
tot_out = 0
day_lines = []

for day in DAYS:
    st.subheader(day)
    c1, c2, c3 = st.columns(3)
    customers = c1.number_input("Customers", min_value=0, step=1, key=f"{day}_cust")
    browsing = c2.number_input("Wi-Fi sales (SSP)", min_value=0, step=500, key=f"{day}_wifi")
    printing = c3.number_input("Printing & other sales (SSP)", min_value=0, step=500, key=f"{day}_print")
    c4, c5, c6 = st.columns(3)
    fuel = c4.number_input("Fuel / generator (SSP)", min_value=0, step=500, key=f"{day}_fuel")
    other = c5.number_input("Other costs (SSP)", min_value=0, step=500, key=f"{day}_other")
    taken = c6.number_input("Cash taken out (SSP)", min_value=0, step=500, key=f"{day}_out")
    notes = st.text_input("Notes (outages, problems, busy times)", key=f"{day}_notes")

    day_sales = browsing + printing
    day_costs = fuel + other
    tot_customers += customers
    tot_browsing += browsing
    tot_printing += printing
    tot_fuel += fuel
    tot_other += other
    tot_out += taken

    line = f"{day}: {customers} customers, {day_sales:,} sales, {day_costs:,} costs"
    if taken:
        line += f", {taken:,} taken out"
    if notes:
        line += f" — {notes}"
    day_lines.append(line)

st.header("Weekly costs")
w1, w2, w3 = st.columns(3)
wages = w1.number_input("Staff wages (SSP)", min_value=0, step=1000, value=260000)
starlink_wk = w2.number_input("Starlink for the week (SSP)", min_value=0, step=500, value=97171)
rent_wk = w3.number_input("Rent for the week (SSP)", min_value=0, step=500, value=44169)
st.caption(
    "Pre-filled from the café's usual week: wages 260,000; Starlink $55/month ÷ 4.33; "
    "rent $25/month ÷ 4.33 — at $100 = 765,000 SSP (rate of Dec 26, 2026). Change them if the week was different."
)

total_sales = tot_browsing + tot_printing
running_costs = tot_fuel + tot_other
total_costs = running_costs + wages + starlink_wk + rent_wk
profit = total_sales - total_costs
avg_per_customer = total_sales / tot_customers if tot_customers else 0
cash_in_box = total_sales - tot_out

st.header("Weekly summary — the numbers that matter")
st.metric("Total customers this week", f"{tot_customers:,}")
st.metric("Total sales (SSP)", f"{total_sales:,}")
st.metric("Daily running costs — fuel & other (SSP)", f"{running_costs:,}")
st.metric("TOTAL COSTS (SSP)", f"{total_costs:,}")
st.metric("WEEK PROFIT (SSP)", f"{profit:,}")
st.metric("Average sales per customer (SSP)", f"{avg_per_customer:,.0f}")
st.metric("Cash that should be in the box (SSP)", f"{cash_in_box:,}")

summary_lines = [
    "JBC-62 Internet Cafe — Weekly Numbers",
    f"Week starting: {week_start}",
    "",
    *day_lines,
    "",
    f"Total customers: {tot_customers:,}",
    f"Total sales: {total_sales:,} SSP",
    f"Total costs: {total_costs:,} SSP",
    f"WEEK PROFIT: {profit:,} SSP",
    f"Cash that should be in the box: {cash_in_box:,} SSP",
]
st.subheader("Copy and send — Saturday night")
st.code("\n".join(summary_lines), language=None)
