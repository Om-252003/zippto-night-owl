
import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.caption("Executive Analytics Dashboard | Post-launch performance")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "processed"

@st.cache_data
def load_data():
    return pd.read_parquet(DATA_DIR / "financial_orders.parquet")

df = load_data()

night = df[df["is_night"]]
day = df[~df["is_night"]]

total_orders = len(df)
night_share = len(night) / total_orders * 100

night_total_cm = night["contribution_margin"].sum()
night_cm_per_order = night_total_cm / len(night)
day_cm_per_order = day["contribution_margin"].mean()

st.subheader("Executive Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Delivered Orders", f"{total_orders:,}")
col2.metric("Night Order Share", f"{night_share:.2f}%")
col3.metric("Night CM / Order", f"₹{night_cm_per_order:,.2f}")
col4.metric("Total Night CM", f"₹{night_total_cm / 100000:,.2f}L")

st.divider()

st.subheader("Night vs Day — Contribution Margin per Order")

chart_data = pd.DataFrame({
    "Period": ["Night", "Day"],
    "CM per Order (₹)": [night_cm_per_order, day_cm_per_order]
})

fig = px.bar(
    chart_data,
    x="Period",
    y="CM per Order (₹)",
    color="Period",
    color_discrete_map={
        "Night": "#F97316",
        "Day": "#2563EB"
    },
    text="CM per Order (₹)",
    title="Profitability Comparison"
)

fig.update_traces(texttemplate="₹%{text:.2f}", textposition="outside")
fig.update_layout(showlegend=False)

st.plotly_chart(fig, use_container_width=True)

st.info(
    "Night operations generate negative contribution margin "
    "after allocated fixed night-operation costs, while "
    "daytime orders remain contribution-positive."
)


st.divider()
st.subheader("🏙️ City-Level Night Profitability")

cities = sorted(night["city_clean"].dropna().unique())

selected_cities = st.multiselect(
    "Select cities to compare",
    options=cities,
    default=cities
)

city_data = night[
    night["city_clean"].isin(selected_cities)
]

if not city_data.empty:

    city_summary = (
        city_data.groupby("city_clean")
        .agg(
            night_orders=("order_id", "size"),
            total_cm=("contribution_margin", "sum")
        )
        .reset_index()
    )

    city_summary["cm_per_order"] = (
        city_summary["total_cm"] /
        city_summary["night_orders"]
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Selected Night Orders",
        f"{city_summary['night_orders'].sum():,}"
    )

    c2.metric(
        "Selected Total Night CM",
        f"₹{city_summary['total_cm'].sum() / 100000:,.2f}L"
    )

    c3.metric(
        "Selected CM / Order",
        f"₹{city_summary['total_cm'].sum() / city_summary['night_orders'].sum():,.2f}"
    )

    left, right = st.columns(2)

    with left:
        fig_total = px.bar(
            city_summary,
            x="city_clean",
            y="total_cm",
            color="city_clean",
            title="Total Night Contribution Margin by City",
            labels={
                "city_clean": "City",
                "total_cm": "Total CM (₹)"
            }
        )

        fig_total.update_layout(showlegend=False)
        st.plotly_chart(fig_total, use_container_width=True)

    with right:
        fig_unit = px.bar(
            city_summary,
            x="city_clean",
            y="cm_per_order",
            color="city_clean",
            title="Night Contribution Margin per Order",
            labels={
                "city_clean": "City",
                "cm_per_order": "CM / Order (₹)"
            }
        )

        fig_unit.update_layout(showlegend=False)
        st.plotly_chart(fig_unit, use_container_width=True)

    st.dataframe(
        city_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("Select at least one city to view profitability.")


st.divider()
st.subheader("🚚 Night vs Day — Operational Performance")

@st.cache_data
def load_delivered_orders():
    return pd.read_parquet(
        DATA_DIR / "cleaned_orders.parquet"
    )

delivered = load_delivered_orders()
post_launch = delivered[delivered["since_launch"]].copy()

post_launch["Period"] = post_launch["is_night"].map({
    True: "Night",
    False: "Day"
})

performance = (
    post_launch.groupby("Period")
    .agg(
        orders=("order_id", "size"),
        aov=("gmv", "mean"),
        gross_gmv=("gmv", "sum"),
        refunded_gmv=("refund_gmv", "sum")
    )
    .reset_index()
)

performance["refund_rate_pct"] = (
    performance["refunded_gmv"].abs() /
    performance["gross_gmv"] * 100
)

post_launch["on_time"] = (
    post_launch["delivered_minutes"] <=
    post_launch["promised_minutes"]
)

on_time = (
    post_launch.groupby("Period")["on_time"]
    .mean() * 100
)

performance["on_time_pct"] = (
    performance["Period"].map(on_time)
)

metric = st.selectbox(
    "Choose a performance metric",
    ["Average Order Value", "On-Time Delivery", "Refund Rate"]
)

metric_columns = {
    "Average Order Value": ("aov", "AOV (₹)"),
    "On-Time Delivery": ("on_time_pct", "On-Time (%)"),
    "Refund Rate": ("refund_rate_pct", "Refund Rate (%)")
}

column, label = metric_columns[metric]

fig_performance = px.bar(
    performance,
    x="Period",
    y=column,
    color="Period",
    color_discrete_map={
        "Night": "#F97316",
        "Day": "#2563EB"
    },
    text=column,
    labels={column: label},
    title=f"Night vs Day — {metric}"
)

fig_performance.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

fig_performance.update_layout(showlegend=False)

st.plotly_chart(fig_performance, use_container_width=True)

st.dataframe(
    performance[
        ["Period", "orders", "aov",
         "on_time_pct", "refund_rate_pct"]
    ].round(2),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "On-time delivery is measured against each order's "
    "promised delivery time. Night and day may have "
    "different delivery promises."
)


st.divider()
st.subheader("🧪 Free-Delivery A/B Experiment")

@st.cache_data
def load_experiment():
    return pd.read_parquet(
        DATA_DIR / "experiment_users.parquet"
    )

experiment = load_experiment()

experiment_summary = (
    experiment.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        night_orders=("night_orders", "sum")
    )
    .reset_index()
)

experiment_summary["orders_per_user"] = (
    experiment_summary["night_orders"] /
    experiment_summary["assigned_users"]
)

# Audited experiment variable CM per assigned user
variable_cm = {
    "control": 38.44,
    "free_delivery": 25.71
}

experiment_summary["variable_cm_per_user"] = (
    experiment_summary["experiment_group"].map(variable_cm)
)

experiment_summary["Group"] = (
    experiment_summary["experiment_group"].map({
        "control": "Control",
        "free_delivery": "Free Delivery"
    })
)

control_orders = experiment_summary.loc[
    experiment_summary["experiment_group"] == "control",
    "orders_per_user"
].iloc[0]

free_orders = experiment_summary.loc[
    experiment_summary["experiment_group"] == "free_delivery",
    "orders_per_user"
].iloc[0]

lift = (free_orders / control_orders - 1) * 100

e1, e2 = st.columns(2)

e1.metric("Night Order Lift", f"+{lift:.2f}%")
e2.metric("Variable CM Difference / User", "−₹12.73")

experiment_metric = st.radio(
    "Compare experiment outcomes",
    ["Night Orders / User", "Variable CM / User"],
    horizontal=True
)

metric_map = {
    "Night Orders / User": "orders_per_user",
    "Variable CM / User": "variable_cm_per_user"
}

selected_metric = metric_map[experiment_metric]

fig_experiment = px.bar(
    experiment_summary,
    x="Group",
    y=selected_metric,
    color="Group",
    text=selected_metric,
    title=f"Experiment: {experiment_metric}"
)

fig_experiment.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

fig_experiment.update_layout(showlegend=False)

st.plotly_chart(fig_experiment, use_container_width=True)

st.dataframe(
    experiment_summary[
        ["Group", "assigned_users",
         "night_orders", "orders_per_user",
         "variable_cm_per_user"]
    ].round(4),
    use_container_width=True,
    hide_index=True
)

st.warning(
    "Free delivery increased night orders but reduced "
    "variable contribution margin per assigned user. "
    "Blanket free delivery is not supported by these results."
)


st.divider()
st.subheader("📈 Four-Week Night Demand Forecast")

night_history = post_launch[
    post_launch["is_night"]
].copy()

night_history["week_start"] = (
    night_history["created_at_ist"]
    .dt.tz_localize(None)
    .dt.to_period("W-SUN")
    .dt.start_time
)

weekly_demand = (
    night_history.groupby("week_start")
    .agg(night_orders=("order_id", "size"))
    .asfreq("W-MON", fill_value=0)
)

recent_average = weekly_demand["night_orders"].tail(4).mean()

future_weeks = pd.date_range(
    start=weekly_demand.index.max() + pd.Timedelta(weeks=1),
    periods=4,
    freq="W-MON"
)

forecast_df = pd.DataFrame({
    "week_start": future_weeks,
    "night_orders": [round(recent_average)] * 4
})

f1, f2, f3 = st.columns(3)

f1.metric("Forecast / Week", f"{recent_average:,.0f}")
f2.metric(
    "Four-Week Forecast",
    f"{forecast_df['night_orders'].sum():,}"
)
f3.metric("Validation MAPE", "2.23%")

import plotly.graph_objects as go

fig_forecast = go.Figure()

fig_forecast.add_trace(
    go.Scatter(
        x=weekly_demand.index,
        y=weekly_demand["night_orders"],
        mode="lines+markers",
        name="Actual Orders",
        line=dict(color="#2563EB", width=3)
    )
)

fig_forecast.add_trace(
    go.Scatter(
        x=[weekly_demand.index[-1]] + future_weeks.tolist(),
        y=[weekly_demand["night_orders"].iloc[-1]] +
          forecast_df["night_orders"].tolist(),
        mode="lines+markers",
        name="Forecast",
        line=dict(color="#F97316", dash="dash", width=3)
    )
)

fig_forecast.update_layout(
    title="Weekly Night Orders: Actual vs Forecast",
    xaxis_title="Week Starting",
    yaxis_title="Night Orders",
    hovermode="x unified"
)

st.plotly_chart(fig_forecast, use_container_width=True)

st.dataframe(
    forecast_df.rename(columns={
        "week_start": "Forecast Week",
        "night_orders": "Predicted Night Orders"
    }),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Forecast uses the most recent four observed weeks. "
    "Validation MAPE is based on only two held-out weeks "
    "and should not be interpreted as guaranteed accuracy."
)
