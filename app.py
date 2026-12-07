from pathlib import Path
from html import escape

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Walmart Retail Link | Demand & Inventory Forecasting",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent


# =========================================================
# 2. WALMART BRAND DESIGN SYSTEM (HIGH-CONTRAST LIGHT UI)
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background-color: #F4F6F9;
    color: #0F172A;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1320px;
    padding: 1.2rem 1.75rem 3rem 1.75rem;
}

h1, h2, h3, h4, p, label, span, div {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* WALMART TOP BRAND HEADER */
.wm-topbar {
    background: linear-gradient(135deg, #001E60 0%, #0053E2 100%);
    border-radius: 14px;
    padding: 20px 26px;
    color: #FFFFFF;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 14px;
    box-shadow: 0 8px 24px rgba(0, 30, 96, 0.12);
    margin-bottom: 18px;
}

.wm-brand-left {
    display: flex;
    align-items: center;
    gap: 14px;
    min-width: 260px;
    flex: 1;
}

.wm-spark-badge {
    width: 44px;
    height: 44px;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 194, 32, 0.55);
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.wm-eyebrow {
    color: #FFC220;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 2px;
}

.wm-title {
    color: #FFFFFF;
    font-size: clamp(1.25rem, 2.2vw, 1.6rem);
    font-weight: 800;
    letter-spacing: -0.4px;
    line-height: 1.2;
}

.wm-subtitle {
    color: #E2ECFF;
    font-size: 0.84rem;
    margin-top: 3px;
}

.wm-pill-group {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}

.wm-pill {
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 999px;
    padding: 6px 12px;
    font-size: 0.75rem;
    font-weight: 600;
    color: #FFFFFF;
    white-space: nowrap;
}

.wm-pill strong {
    color: #FFC220;
}

/* KPI CARDS */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-top: 4px solid #0053E2;
    border-radius: 12px;
    padding: 16px 18px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    height: 100%;
    box-sizing: border-box;
    overflow: hidden;
}

.kpi-card.spark { border-top-color: #FFC220; }
.kpi-card.navy  { border-top-color: #001E60; }
.kpi-card.green { border-top-color: #16803C; }

.kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 8px;
}

.kpi-label {
    color: #334155;
    font-size: 0.72rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
}

.kpi-tag {
    font-size: 0.68rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 999px;
    white-space: nowrap;
}

.tag-blue   { background: #E8F0FE; color: #0043B8; }
.tag-yellow { background: #FFF4D4; color: #7A4F00; }
.tag-green  { background: #E3F5EA; color: #126B31; }
.tag-red    { background: #FDE8E8; color: #A61B1B; }

.kpi-value {
    color: #001E60;
    font-size: clamp(1.45rem, 2vw, 1.75rem);
    font-weight: 800;
    letter-spacing: -0.6px;
    line-height: 1.15;
    font-variant-numeric: tabular-nums;
}

.kpi-sub {
    color: #475569;
    font-size: 0.79rem;
    line-height: 1.35;
    margin-top: 6px;
    word-wrap: break-word;
}

/* DRIVER & ACTION CARDS */
.card-header-title {
    color: #001E60;
    font-size: 1.05rem;
    font-weight: 800;
    margin-bottom: 2px;
}

.card-header-sub {
    color: #475569;
    font-size: 0.83rem;
    margin-bottom: 12px;
}

.driver-box {
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-left: 4px solid #0053E2;
    border-radius: 10px;
    padding: 13px 15px;
    margin-bottom: 10px;
    word-wrap: break-word;
}

.driver-box.highlight {
    border-left-color: #FFC220;
    background: #FFFDF5;
}

.driver-title {
    color: #001E60;
    font-weight: 800;
    font-size: 0.89rem;
    margin-bottom: 4px;
}

.driver-text {
    color: #1E293B;
    font-size: 0.83rem;
    line-height: 1.48;
}

.action-banner {
    background: #EAF1FF;
    border: 1px solid #B6CEFF;
    border-left: 5px solid #0053E2;
    border-radius: 12px;
    padding: 15px 18px;
    margin-top: 10px;
    margin-bottom: 16px;
    word-wrap: break-word;
}

.action-banner-title {
    color: #001E60;
    font-weight: 800;
    font-size: 0.94rem;
    margin-bottom: 4px;
}

.action-banner-body {
    color: #0F172A;
    font-size: 0.85rem;
    line-height: 1.5;
}

/* NATIVE CONTAINER POLISH */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border-color: #CBD5E1 !important;
    border-radius: 14px !important;
}

/* TABS STYLING (HIGH CONTRAST IN BOTH LIGHT & DARK BROWSER MODES) */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: #DDE5F0;
    padding: 6px;
    border-radius: 12px;
    flex-wrap: wrap;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    padding: 9px 15px;
    font-weight: 700;
    font-size: 0.85rem;
    color: #1E293B !important;
    background-color: transparent;
}

.stTabs [data-baseweb="tab"] p {
    color: #1E293B !important;
    font-weight: 700 !important;
}

.stTabs [aria-selected="true"] {
    background-color: #FFFFFF !important;
    color: #0053E2 !important;
    box-shadow: 0 2px 6px rgba(0, 30, 96, 0.10);
}

.stTabs [aria-selected="true"] p {
    color: #0053E2 !important;
}

.stSelectbox label, .stSlider label {
    color: #001E60 !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
}

.wm-footer {
    text-align: center;
    color: #475569;
    font-size: 0.77rem;
    font-weight: 600;
    padding-top: 24px;
    border-top: 1px solid #CBD5E1;
    margin-top: 24px;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. CHART CONTRAST HELPER & DATA ENGINE
# =========================================================

def style_walmart_chart(fig, title_text, y_title="", x_title="", height=420, y_prefix="", show_legend=True):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        height=height,
        margin=dict(l=20, r=20, t=80 if show_legend else 55, b=25),
        font=dict(color="#0F172A", size=12, family="Plus Jakarta Sans"),
        title=dict(
            text=title_text,
            font=dict(color="#001E60", size=15, family="Plus Jakarta Sans"),
            x=0.01,
            y=0.96
        ),
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0.0,
            font=dict(color="#0F172A", size=12),
            bgcolor="rgba(255,255,255,0.9)"
        ),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#001E60", font_color="#FFFFFF", font_size=12)
    )
    fig.update_xaxes(
        title_text=x_title,
        title_font=dict(color="#1E293B", size=12),
        tickfont=dict(color="#1E293B", size=11),
        gridcolor="#E2E8F0",
        linecolor="#CBD5E1",
        automargin=True
    )
    fig.update_yaxes(
        title_text=y_title,
        title_font=dict(color="#1E293B", size=12),
        tickfont=dict(color="#1E293B", size=11),
        tickprefix=y_prefix,
        gridcolor="#E2E8F0",
        linecolor="#CBD5E1",
        automargin=True
    )
    return fig


@st.cache_data
def load_and_analyze():
    hist_path = BASE_DIR / "Walmart_DataSet.csv"
    if not hist_path.exists():
        hist_path = BASE_DIR / "Walmart DataSet.csv"

    fore_path = BASE_DIR / "walmart_12week_forecast.csv"

    df = pd.read_csv(hist_path)
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
    df = df.sort_values(["Store", "Date"]).reset_index(drop=True)
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)

    fore = pd.read_csv(fore_path)
    fore["Date"] = pd.to_datetime(fore["Date"])
    fore = fore.sort_values(["Store", "Date"]).reset_index(drop=True)

    store_rows = []
    for store_id, grp in df.groupby("Store"):
        r_unemp, p_unemp = stats.pearsonr(grp["Unemployment"], grp["Weekly_Sales"])
        r_temp, p_temp = stats.pearsonr(grp["Temperature"], grp["Weekly_Sales"])
        r_cpi, p_cpi = stats.pearsonr(grp["CPI"], grp["Weekly_Sales"])
        r_fuel, p_fuel = stats.pearsonr(grp["Fuel_Price"], grp["Weekly_Sales"])

        hol_mean = grp[grp["Holiday_Flag"] == 1]["Weekly_Sales"].mean()
        non_hol_mean = grp[grp["Holiday_Flag"] == 0]["Weekly_Sales"].mean()
        hol_lift_pct = ((hol_mean - non_hol_mean) / non_hol_mean) * 100

        store_rows.append({
            "Store": int(store_id),
            "Total_Sales": grp["Weekly_Sales"].sum(),
            "Mean_Sales": grp["Weekly_Sales"].mean(),
            "Std_Sales": grp["Weekly_Sales"].std(),
            "Holiday_Lift_Pct": hol_lift_pct,
            "r_Unemployment": r_unemp,
            "p_Unemployment": p_unemp,
            "r_Temperature": r_temp,
            "p_Temperature": p_temp,
            "r_CPI": r_cpi,
            "p_CPI": p_cpi,
            "r_Fuel": r_fuel,
            "p_Fuel": p_fuel,
            "Latest_Unemployment": grp["Unemployment"].iloc[-1],
            "Latest_CPI": grp["CPI"].iloc[-1],
            "Avg_Temp": grp["Temperature"].mean()
        })

    diag_df = pd.DataFrame(store_rows).sort_values("Total_Sales", ascending=False).reset_index(drop=True)
    diag_df["Rank"] = diag_df.index + 1

    return df, fore, diag_df


try:
    df_hist, df_fore, df_diag = load_and_analyze()
except FileNotFoundError as e:
    st.error(f"Missing required CSV file: {e}")
    st.stop()


def explain_driver(r_val, p_val, factor_label, positive_note, negative_note):
    if p_val >= 0.05 or abs(r_val) < 0.15:
        return (
            f"Minimal direct sensitivity (r = {r_val:+.2f}, p = {p_val:.3f}). "
            f"Store demand stays resilient regardless of routine fluctuations in {factor_label.lower()}."
        )
    strength = "Strong" if abs(r_val) >= 0.5 else "Moderate"
    if r_val < 0:
        return f"{strength} downward pressure (r = {r_val:+.2f}, p = {p_val:.3f}): {negative_note}"
    return f"{strength} positive alignment (r = {r_val:+.2f}, p = {p_val:.3f}): {positive_note}"


# =========================================================
# 4. WALMART TOP BRAND HEADER
# =========================================================

walmart_spark_svg = """
<svg width="26" height="26" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16.2" y="2" width="3.6" height="9.2" rx="1.8" fill="#FFC220"/>
  <rect x="16.2" y="24.8" width="3.6" height="9.2" rx="1.8" fill="#FFC220"/>
  <rect x="16.2" y="2" width="3.6" height="9.2" rx="1.8" transform="rotate(60 18 18)" fill="#FFC220"/>
  <rect x="16.2" y="24.8" width="3.6" height="9.2" rx="1.8" transform="rotate(60 18 18)" fill="#FFC220"/>
  <rect x="16.2" y="2" width="3.6" height="9.2" rx="1.8" transform="rotate(120 18 18)" fill="#FFC220"/>
  <rect x="16.2" y="24.8" width="3.6" height="9.2" rx="1.8" transform="rotate(120 18 18)" fill="#FFC220"/>
</svg>
"""

st.markdown(f"""
<div class="wm-topbar">
    <div class="wm-brand-left">
        <div class="wm-spark-badge">{walmart_spark_svg}</div>
        <div>
            <div class="wm-eyebrow">WALMART RETAIL OPERATIONS · SUPPLY & DEMAND</div>
            <div class="wm-title">Store Sales & 12-Week Inventory Command</div>
            <div class="wm-subtitle">Diagnose why weekly revenue shifts and plan stock allocation across 45 stores.</div>
        </div>
    </div>
    <div class="wm-pill-group">
        <div class="wm-pill">Network: <strong>45 Stores</strong></div>
        <div class="wm-pill">Model: <strong>Random Forest TS</strong></div>
        <div class="wm-pill">Horizon: <strong>12 Weeks</strong></div>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 5. COMMAND CONTROLS
# =========================================================

store_ids = sorted(df_hist["Store"].unique().tolist())

with st.container(border=True):
    ctrl1, ctrl2, ctrl3, ctrl4 = st.columns([1.15, 1.25, 1.25, 1.25], gap="medium")

    with ctrl1:
        selected_store = st.selectbox(
            "Target Store Outlet",
            store_ids,
            index=0,
            format_func=lambda x: f"Store #{x:02d} (Rank #{int(df_diag[df_diag['Store']==x]['Rank'].iloc[0])})",
            help="Switches all KPIs, forecast charts, and root-cause diagnostics to this specific outlet."
        )

    with ctrl2:
        compare_choice = st.selectbox(
            "Benchmark Comparison",
            ["45-Store Chain Average"] + [f"Store #{s:02d}" for s in store_ids if s != selected_store],
            index=0,
            help="Overlays a dotted reference curve on the forecast chart to compare against the chain average or a peer store."
        )

    with ctrl3:
        history_weeks = st.slider(
            "Historical Lookback (Weeks)",
            min_value=26,
            max_value=143,
            value=52,
            step=13,
            help="Adjusts how many past weeks of actual sales appear before the 12-week forecast."
        )

    with ctrl4:
        safety_stock_pct = st.slider(
            "Safety Stock Buffer (%)",
            min_value=0,
            max_value=25,
            value=10,
            step=5,
            help="Adds a replenishment cushion above forecasted demand to prevent stockouts during peak weeks."
        )


# =========================================================
# 6. STORE METRIC STRIP
# =========================================================

s_hist = df_hist[df_hist["Store"] == selected_store].copy()
s_fore = df_fore[df_fore["Store"] == selected_store].copy()
s_meta = df_diag[df_diag["Store"] == selected_store].iloc[0]

chain_avg = df_hist["Weekly_Sales"].mean()
vs_chain_pct = ((s_meta["Mean_Sales"] - chain_avg) / chain_avg) * 100

fore_avg = s_fore["Weekly_Sales"].mean()
prior_12_avg = s_hist["Weekly_Sales"].tail(12).mean()
fore_vs_prior_pct = ((fore_avg - prior_12_avg) / prior_12_avg) * 100

rank_num = int(s_meta["Rank"])
tier_label = "Top Tier" if rank_num <= 15 else ("Mid Tier" if rank_num <= 30 else "Watchlist")
tier_class = "tag-green" if rank_num <= 15 else ("tag-blue" if rank_num <= 30 else "tag-yellow")

unemp_r = s_meta["r_Unemployment"]
unemp_tag = "High Risk" if unemp_r <= -0.35 else ("Moderate" if unemp_r <= -0.15 else "Resilient")
unemp_tag_cls = "tag-red" if unemp_r <= -0.35 else ("tag-yellow" if unemp_r <= -0.15 else "tag-green")

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Historical Avg</span>
            <span class="kpi-tag {tier_class}">#{rank_num}/45 · {tier_label}</span>
        </div>
        <div class="kpi-value">${s_meta['Mean_Sales']/1e6:.2f}M</div>
        <div class="kpi-sub">{vs_chain_pct:+.1f}% vs. chain avg (${chain_avg/1e6:.2f}M)</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card spark">
        <div class="kpi-top">
            <span class="kpi-label">12-Wk Forecast</span>
            <span class="kpi-tag tag-yellow">Q4 Cycle</span>
        </div>
        <div class="kpi-value">${fore_avg/1e6:.2f}M</div>
        <div class="kpi-sub">{fore_vs_prior_pct:+.1f}% vs. prior 12-week baseline</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card green">
        <div class="kpi-top">
            <span class="kpi-label">Holiday Lift</span>
            <span class="kpi-tag tag-green">Seasonality</span>
        </div>
        <div class="kpi-value">{s_meta['Holiday_Lift_Pct']:+.1f}%</div>
        <div class="kpi-sub">Avg boost during holiday weeks</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card navy">
        <div class="kpi-top">
            <span class="kpi-label">Jobless Impact</span>
            <span class="kpi-tag {unemp_tag_cls}">{unemp_tag}</span>
        </div>
        <div class="kpi-value">{unemp_r:+.2f} r</div>
        <div class="kpi-sub">Local unemployment: {s_meta['Latest_Unemployment']:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# =========================================================
# 7. THREE FOCUSED WORKSPACES
# =========================================================

tab_what, tab_why, tab_bench = st.tabs([
    "1. What Is Happening — 12-Week Forecast & Stock Plan",
    "2. Why Is It Happening — Macro & Seasonal Drivers",
    "3. Chain-Wide Findings (Questions 1a to 1f)"
])


# ---------------------------------------------------------
# TAB 1: WHAT IS HAPPENING
# ---------------------------------------------------------
with tab_what:
    plot_hist = s_hist.tail(history_weeks)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=plot_hist["Date"],
        y=plot_hist["Weekly_Sales"],
        mode="lines",
        name=f"Store #{selected_store:02d} Actual",
        line=dict(color="#0053E2", width=2.8)
    ))

    hol_df = plot_hist[plot_hist["Holiday_Flag"] == 1]
    if not hol_df.empty:
        fig.add_trace(go.Scatter(
            x=hol_df["Date"],
            y=hol_df["Weekly_Sales"],
            mode="markers",
            name="Holiday Week",
            marker=dict(color="#FFC220", size=9, symbol="diamond", line=dict(color="#001E60", width=1.2))
        ))

    bridge_x = pd.concat([plot_hist["Date"].tail(1), s_fore["Date"]])
    bridge_y = pd.concat([plot_hist["Weekly_Sales"].tail(1), s_fore["Weekly_Sales"]])

    fig.add_trace(go.Scatter(
        x=bridge_x,
        y=bridge_y,
        mode="lines+markers",
        name="12-Wk Forecast",
        line=dict(color="#D97706", width=2.8, dash="dash"),
        marker=dict(color="#FFC220", size=7, line=dict(color="#001E60", width=1.1))
    ))

    if safety_stock_pct > 0:
        upper_band = s_fore["Weekly_Sales"] * (1 + safety_stock_pct / 100.0)
        fig.add_trace(go.Scatter(
            x=s_fore["Date"],
            y=upper_band,
            mode="lines",
            name=f"Stock Target (+{safety_stock_pct}%)",
            line=dict(color="#16803C", width=2.0, dash="dot")
        ))

    if compare_choice == "45-Store Chain Average":
        chain_line = df_hist[df_hist["Date"].isin(plot_hist["Date"])].groupby("Date")["Weekly_Sales"].mean().reset_index()
        fig.add_trace(go.Scatter(
            x=chain_line["Date"],
            y=chain_line["Weekly_Sales"],
            mode="lines",
            name="Chain Average",
            line=dict(color="#64748B", width=1.8, dash="dot")
        ))
    else:
        peer_id = int(compare_choice.replace("Store #", ""))
        peer_line = df_hist[(df_hist["Store"] == peer_id) & (df_hist["Date"].isin(plot_hist["Date"]))]
        fig.add_trace(go.Scatter(
            x=peer_line["Date"],
            y=peer_line["Weekly_Sales"],
            mode="lines",
            name=f"Store #{peer_id:02d} Actual",
            line=dict(color="#475569", width=1.8, dash="dot")
        ))

    fig = style_walmart_chart(
        fig,
        title_text=f"Store #{selected_store:02d}: Historical Weekly Revenue vs. 12-Week Forecast",
        y_title="Weekly Revenue ($)",
        x_title="Week Ending Date",
        height=440,
        y_prefix="$",
        show_legend=True
    )

    with st.container(border=True):
        st.plotly_chart(fig, use_container_width=True)

    peak_wk = s_fore.loc[s_fore["Weekly_Sales"].idxmax()]
    low_wk = s_fore.loc[s_fore["Weekly_Sales"].idxmin()]
    total_proj = s_fore["Weekly_Sales"].sum()
    total_stock_target = total_proj * (1 + safety_stock_pct / 100.0)

    st.markdown(f"""
    <div class="action-banner">
        <div class="action-banner-title">Supply Chain & Inventory Action Plan for Store #{selected_store:02d}</div>
        <div class="action-banner-body">
            Over the next 12 weeks, Store #{selected_store:02d} is projected to generate <b>${total_proj:,.0f}</b> in total sales
            (requiring <b>${total_stock_target:,.0f}</b> in stocked inventory with your <b>{safety_stock_pct}%</b> safety buffer).
            Demand peaks on <b>{peak_wk['Date'].strftime('%b %d, %Y')}</b> at <b>${peak_wk['Weekly_Sales']:,.0f}</b>
            and drops to a post-holiday low of <b>${low_wk['Weekly_Sales']:,.0f}</b> on <b>{low_wk['Date'].strftime('%b %d, %Y')}</b>.
            Ramp distribution center shipments 2 weeks prior to peak week and throttle reorders immediately after Week 52 to prevent January overstock.
        </div>
    </div>
    """, unsafe_allow_html=True)

    hdr_col, btn_col = st.columns([4, 1])
    with hdr_col:
        st.markdown(f"#### Weekly Replenishment Schedule (Store #{selected_store:02d})")
    with btn_col:
        export_df = s_fore.copy()
        export_df["Recommended_Stock_Target"] = (export_df["Weekly_Sales"] * (1 + safety_stock_pct / 100.0)).round(2)
        st.download_button(
            "Export Schedule CSV",
            data=export_df.to_csv(index=False).encode("utf-8"),
            file_name=f"walmart_store_{selected_store:02d}_12wk_plan.csv",
            mime="text/csv",
            use_container_width=True
        )

    sched = s_fore.copy()
    sched["Week #"] = [f"Week +{i}" for i in range(1, len(sched) + 1)]
    sched["Date"] = sched["Date"].dt.strftime("%Y-%m-%d")
    sched["Calendar Event"] = np.where(sched["Holiday_Flag"] == 1, "Holiday Peak Week", "Standard Trading Week")
    sched["Forecasted Sales ($)"] = sched["Weekly_Sales"].round(2)
    sched[f"Stock Target (+{safety_stock_pct}%)"] = (sched["Weekly_Sales"] * (1 + safety_stock_pct / 100.0)).round(2)

    st.dataframe(
        sched[["Week #", "Date", "Calendar Event", "Forecasted Sales ($)", f"Stock Target (+{safety_stock_pct}%)"]],
        use_container_width=True,
        hide_index=True
    )


# ---------------------------------------------------------
# TAB 2: WHY IS IT HAPPENING
# ---------------------------------------------------------
with tab_why:
    left_diag, right_diag = st.columns([1.1, 1], gap="large")

    with left_diag:
        with st.container(border=True):
            st.markdown(
                f'<div class="card-header-title">External Factor Elasticity — Store #{selected_store:02d}</div>'
                '<div class="card-header-sub">Select an economic or weather variable to inspect its linear trend against weekly revenue.</div>',
                unsafe_allow_html=True
            )

            factor = st.selectbox(
                "Select External Variable",
                ["Unemployment", "CPI", "Temperature", "Fuel_Price"],
                format_func=lambda x: {
                    "Unemployment": "Local Unemployment Rate (%)",
                    "CPI": "Consumer Price Index (CPI Inflation)",
                    "Temperature": "Regional Temperature (°F)",
                    "Fuel_Price": "Regional Fuel Price ($/gal)"
                }[x]
            )

            s_plot = s_hist.copy()
            s_plot["Week Category"] = s_plot["Holiday_Flag"].map({0: "Standard Week", 1: "Holiday Week"})

            fig_scat = go.Figure()

            for wk_cat, color_hex in [("Standard Week", "#0053E2"), ("Holiday Week", "#FFC220")]:
                sub = s_plot[s_plot["Week Category"] == wk_cat]
                fig_scat.add_trace(go.Scatter(
                    x=sub[factor],
                    y=sub["Weekly_Sales"],
                    mode="markers",
                    name=wk_cat,
                    marker=dict(color=color_hex, size=8, opacity=0.88, line=dict(width=0.8, color="#001E60"))
                ))

            x_vals = s_plot[factor].to_numpy(dtype=float)
            y_vals = s_plot["Weekly_Sales"].to_numpy(dtype=float)
            slope, intercept = np.polyfit(x_vals, y_vals, 1)
            x_line = np.linspace(x_vals.min(), x_vals.max(), 50)
            y_line = slope * x_line + intercept

            fig_scat.add_trace(go.Scatter(
                x=x_line,
                y=y_line,
                mode="lines",
                name="OLS Trendline",
                line=dict(color="#001E60", width=2.4, dash="dash")
            ))

            fig_scat = style_walmart_chart(
                fig_scat,
                title_text=f"Weekly Revenue vs. {factor}",
                y_title="Weekly Sales ($)",
                x_title=factor,
                height=360,
                y_prefix="$",
                show_legend=True
            )
            st.plotly_chart(fig_scat, use_container_width=True)

    with right_diag:
        with st.container(border=True):
            st.markdown(
                f'<div class="card-header-title">Why Sales Move at Store #{selected_store:02d}</div>'
                '<div class="card-header-sub">Plain-English diagnostic breakdown derived from 143 weeks of store history.</div>',
                unsafe_allow_html=True
            )

            drivers = [
                (
                    "Holiday & Q4 Seasonal Surge (Question 1b)",
                    f"Holiday weeks lift revenue by <b>{s_meta['Holiday_Lift_Pct']:+.1f}%</b> over non-holiday weeks. "
                    "Traffic concentrates heavily in late November (Thanksgiving/Black Friday) and December (Christmas gifting) before cooling in January.",
                    True
                ),
                (
                    "Local Labor Market / Unemployment (Question 1a)",
                    explain_driver(
                        s_meta["r_Unemployment"], s_meta["p_Unemployment"], "Unemployment",
                        "sales rose alongside regional shifts over the period.",
                        "rising local joblessness directly reduces basket size and discretionary purchases."
                    ),
                    False
                ),
                (
                    "Inflation & Consumer Price Index (Question 1d)",
                    explain_driver(
                        s_meta["r_CPI"], s_meta["p_CPI"], "CPI",
                        "nominal dollar sales grew in step with retail price inflation on everyday essentials.",
                        "higher consumer prices compress customer purchasing power at this location."
                    ),
                    False
                ),
                (
                    "Seasonal Weather / Temperature (Question 1c)",
                    explain_driver(
                        s_meta["r_Temperature"], s_meta["p_Temperature"], "Temperature",
                        "warmer months coincide with stronger foot traffic and seasonal category demand.",
                        "cooler autumn/winter temperatures align with peak Q4 holiday shopping demand."
                    ),
                    False
                )
            ]

            for d_title, d_body, is_hi in drivers:
                cls = "driver-box highlight" if is_hi else "driver-box"
                st.markdown(f"""
                <div class="{cls}">
                    <div class="driver-title">{d_title}</div>
                    <div class="driver-text">{d_body}</div>
                </div>
                """, unsafe_allow_html=True)

    m_profile = s_hist.groupby(["Month", "Month_Name"])["Weekly_Sales"].mean().reset_index().sort_values("Month")
    m_profile["Season"] = np.where(m_profile["Month"].isin([11, 12]), "Q4 Holiday Peak", "Regular Months")

    fig_m = px.bar(
        m_profile,
        x="Month_Name",
        y="Weekly_Sales",
        color="Season",
        color_discrete_map={"Q4 Holiday Peak": "#FFC220", "Regular Months": "#0053E2"}
    )
    fig_m = style_walmart_chart(
        fig_m,
        title_text=f"Store #{selected_store:02d}: Average Weekly Sales by Month (Seasonal Pattern)",
        y_title="Avg Weekly Sales ($)",
        x_title="Calendar Month",
        height=340,
        y_prefix="$",
        show_legend=True
    )

    with st.container(border=True):
        st.plotly_chart(fig_m, use_container_width=True)


# ---------------------------------------------------------
# TAB 3: CHAIN-WIDE BENCHMARKS (QUESTIONS 1a - 1f)
# ---------------------------------------------------------
with tab_bench:
    top_s = df_diag.iloc[0]
    worst_s = df_diag.iloc[-1]

    top_series = df_hist[df_hist["Store"] == top_s["Store"]]["Weekly_Sales"]
    worst_series = df_hist[df_hist["Store"] == worst_s["Store"]]["Weekly_Sales"]
    t_stat, p_val = stats.ttest_ind(top_series, worst_series, equal_var=False)

    diff_wk = top_s["Mean_Sales"] - worst_s["Mean_Sales"]
    diff_pct = (diff_wk / worst_s["Mean_Sales"]) * 100

    st.markdown(f"""
    <div class="action-banner">
        <div class="action-banner-title">Chain-Wide Executive Takeaways (Questions 1a through 1f)</div>
        <div class="action-banner-body">
            <b>Top Outlet (1e):</b> Store #{int(top_s['Store']):02d} leads the chain at <b>${top_s['Mean_Sales']:,.0f}/week</b>
            (${top_s['Total_Sales']/1e6:.2f}M cumulative).
            <b>Lowest Outlet (1f):</b> Store #{int(worst_s['Store']):02d} averages <b>${worst_s['Mean_Sales']:,.0f}/week</b>.
            The <b>${diff_wk:,.0f}/week ({diff_pct:.1f}%)</b> gap between highest and lowest performers is statistically overwhelming
            (Welch's <b>t = {t_stat:.2f}, p = {p_val:.2e}</b>), driven by store format size and regional market density.
        </div>
    </div>
    """, unsafe_allow_html=True)

    b1, b2 = st.columns(2, gap="large")

    with b1:
        unemp_worst = df_diag.sort_values("r_Unemployment").head(10)
        fig_u = px.bar(
            unemp_worst,
            x=unemp_worst["Store"].apply(lambda s: f"#{s:02d}"),
            y="r_Unemployment"
        )
        fig_u.update_traces(marker_color="#001E60")
        fig_u = style_walmart_chart(
            fig_u,
            title_text="1a. Top 10 Stores Most Hurt by Rising Unemployment",
            y_title="Pearson Correlation (r)",
            x_title="Store ID",
            height=350,
            show_legend=False
        )
        with st.container(border=True):
            st.plotly_chart(fig_u, use_container_width=True)

    with b2:
        tb_df = pd.concat([df_diag.head(5), df_diag.tail(5)])
        tb_df["Segment"] = ["Top 5 Stores"] * 5 + ["Bottom 5 Stores"] * 5
        fig_tb = px.bar(
            tb_df,
            x=tb_df["Store"].apply(lambda s: f"#{s:02d}"),
            y="Mean_Sales",
            color="Segment",
            color_discrete_map={"Top 5 Stores": "#0053E2", "Bottom 5 Stores": "#FFC220"}
        )
        fig_tb = style_walmart_chart(
            fig_tb,
            title_text="1e & 1f. Top 5 vs. Bottom 5 Outlets (Avg Weekly Sales)",
            y_title="Avg Weekly Sales ($)",
            x_title="Store ID",
            height=350,
            y_prefix="$",
            show_legend=True
        )
        with st.container(border=True):
            st.plotly_chart(fig_tb, use_container_width=True)

    st.markdown("#### Complete 45-Store Performance & Macro Elasticity Scorecard")
    scorecard = df_diag[[
        "Rank", "Store", "Total_Sales", "Mean_Sales", "Holiday_Lift_Pct",
        "r_Unemployment", "r_CPI", "r_Temperature"
    ]].copy()
    scorecard.columns = [
        "Rank", "Store ID", "Cumulative Sales ($)", "Avg Weekly Sales ($)",
        "Holiday Lift (%)", "Unemployment (r)", "CPI (r)", "Temperature (r)"
    ]
    st.dataframe(scorecard.round(3), use_container_width=True, hide_index=True)


# =========================================================
# 8. FOOTER
# =========================================================

st.markdown("""
<div class="wm-footer">
    WALMART RETAIL OPERATIONS ANALYTICS · 45 OUTLETS · RANDOM FOREST 12-WEEK FORECASTING PIPELINE
</div>
""", unsafe_allow_html=True)
