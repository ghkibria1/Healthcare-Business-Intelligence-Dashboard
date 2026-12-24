import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Healthcare BI Dashboard", page_icon="🏥", layout="wide")
st.title("🏥 Healthcare Business Intelligence Dashboard")
st.caption("Portfolio project | Synthetic data | Operational, clinical-flow and financial performance")

@st.cache_data
def load_data():
    path = Path(__file__).parent / "data" / "healthcare_encounters.csv"
    data = pd.read_csv(path, parse_dates=["visit_date"])
    data["month"] = data["visit_date"].dt.to_period("M").astype(str)
    return data

df = load_data()

st.sidebar.header("Dashboard filters")
min_date, max_date = df["visit_date"].min().date(), df["visit_date"].max().date()
date_range = st.sidebar.date_input("Visit date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date
departments = st.sidebar.multiselect("Department", sorted(df.department.unique()),
                                     default=sorted(df.department.unique()))
visit_types = st.sidebar.multiselect("Visit type", sorted(df.visit_type.unique()),
                                     default=sorted(df.visit_type.unique()))
filtered = df[
    df.visit_date.between(pd.Timestamp(start_date), pd.Timestamp(end_date)) &
    df.department.isin(departments) & df.visit_type.isin(visit_types)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

total_visits = len(filtered)
avg_wait = filtered.waiting_time_minutes.mean()
admission_rate = (filtered.admitted.eq("Yes").mean() * 100)
avg_satisfaction = filtered.satisfaction_score.mean()
readmit_base = filtered[filtered.admitted.eq("Yes")]
readmit_rate = readmit_base.readmitted_30d.eq("Yes").mean() * 100 if len(readmit_base) else 0
revenue = filtered.total_charge_gbp.sum()

c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Total encounters", f"{total_visits:,}")
c2.metric("Average wait", f"{avg_wait:.0f} min")
c3.metric("Admission rate", f"{admission_rate:.1f}%")
c4.metric("Avg. satisfaction", f"{avg_satisfaction:.2f}/5")
c5.metric("Total charges", f"£{revenue:,.0f}")

st.divider()
left,right = st.columns(2)
with left:
    st.subheader("Encounter volume by month")
    monthly = filtered.groupby("month", as_index=False).size().rename(columns={"size":"encounters"})
    fig = px.line(monthly, x="month", y="encounters", markers=True,
                  labels={"month":"Month","encounters":"Encounters"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Encounters by department")
    by_dept = filtered.groupby("department", as_index=False).size().rename(columns={"size":"encounters"})
    fig = px.bar(by_dept, x="department", y="encounters", color="department",
                 labels={"department":"Department","encounters":"Encounters"})
    st.plotly_chart(fig, use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Waiting time by department")
    waits = filtered.groupby("department", as_index=False).waiting_time_minutes.mean().sort_values("waiting_time_minutes")
    fig = px.bar(waits, x="waiting_time_minutes", y="department", orientation="h",
                 labels={"waiting_time_minutes":"Average wait (minutes)","department":"Department"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Visit mix")
    mix = filtered.groupby("visit_type", as_index=False).size().rename(columns={"size":"encounters"})
    fig = px.pie(mix, names="visit_type", values="encounters", hole=.45)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Financial and patient-experience indicators")
left,right = st.columns(2)
with left:
    fin = filtered.groupby("department", as_index=False).total_charge_gbp.sum()
    fig = px.bar(fin, x="department", y="total_charge_gbp",
                 labels={"total_charge_gbp":"Total charges (£)","department":"Department"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    sat = filtered.groupby("department", as_index=False).satisfaction_score.mean()
    fig = px.bar(sat, x="department", y="satisfaction_score",
                 labels={"satisfaction_score":"Average score (out of 5)","department":"Department"},
                 range_y=[0,5])
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Operational summary by department")
summary = filtered.groupby("department").agg(
    encounters=("encounter_id","count"),
    avg_wait_minutes=("waiting_time_minutes","mean"),
    avg_length_of_stay_days=("length_of_stay_days","mean"),
    admission_rate=("admitted",lambda x: (x=="Yes").mean()*100),
    avg_satisfaction=("satisfaction_score","mean"),
    total_charges_gbp=("total_charge_gbp","sum")
).reset_index()
st.dataframe(summary.style.format({
    "avg_wait_minutes":"{:.1f}", "avg_length_of_stay_days":"{:.1f}",
    "admission_rate":"{:.1f}%", "avg_satisfaction":"{:.2f}",
    "total_charges_gbp":"£{:,.2f}"
}), use_container_width=True, hide_index=True)

with st.expander("Readmission indicator and data notes"):
    st.write(f"30-day readmission indicator among admitted encounters in this filtered view: **{readmit_rate:.1f}%**.")
    st.write("This is a synthetic teaching dataset. It is not a clinically validated measure and must not be used for patient-care decisions.")
    st.write("The dataset contains one row per encounter. The readmission field is simulated and does not represent linked longitudinal patient records.")

st.download_button("Download filtered data (CSV)", filtered.drop(columns=["month"]).to_csv(index=False),
                   file_name="filtered_healthcare_encounters.csv", mime="text/csv")
st.caption("Built with Python, Streamlit, Pandas and Plotly. All records are synthetic.")
