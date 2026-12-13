"""
dashboards.py - the three "analysis" tabs of the app: data dashboard, model performance, about.
All numbers come from the deployment bundle, so the app never needs the CSV files.
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import flight_risk as fr
from i18n import DAYS, FEATURE_NAMES, MONTHS

AIR, DEST = fr.AIRLINE_COL, fr.DEST_COL
MIN_GROUP = 30          # hide groups smaller than this in the dashboard
MIN_AIRLINE = 100       # minimum flights to rank an airline or a destination


def show_chart(target, fig):
    """Works on old and new Streamlit: use_container_width was replaced by width="stretch"."""
    try:
        target.plotly_chart(fig, width="stretch")
    except TypeError:
        target.plotly_chart(fig, use_container_width=True)


def show_table(target, df, **kw):
    try:
        target.dataframe(df, width="stretch", **kw)
    except TypeError:
        target.dataframe(df, use_container_width=True, **kw)


def style(fig):
    """One look for every chart: Cairo font, transparent background, soft grid."""
    fig.update_layout(font=dict(family="Cairo, sans-serif", color=fr.INK), paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", title_font=dict(size=16, color=fr.INK))
    fig.update_xaxes(gridcolor="rgba(255,255,255,.07)", zerolinecolor="rgba(255,255,255,.18)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,.07)", zerolinecolor="rgba(255,255,255,.18)")
    return fig


def _layout(fig, height=320, **kw):
    fig.update_layout(height=height, margin=dict(t=40, b=10, l=10, r=10), showlegend=kw.pop("legend", False), **kw)
    return style(fig)


def _rate_table(df, col, min_n):
    g = df.groupby(col)["delayed"].agg(["size", "mean"]).rename(columns={"size": "flights", "mean": "rate"})
    return g[g["flights"] >= min_n]


def _bar_colors(rates, avg):
    return [fr.COLORS["High"] if r > avg + 0.03 else fr.COLORS["Low"] if r < avg - 0.03 else fr.NEUTRAL for r in rates]


def _rate_bar(labels, rates, flights, avg, title, t, horizontal=False):
    hover = [f"{n:,} {t['flights_n']}" for n in flights]
    kw = dict(marker_color=_bar_colors(rates, avg), text=[f"{r * 100:.0f}%" for r in rates],
              textposition="auto", hovertext=hover, hoverinfo="text+y" if not horizontal else "text+x")
    if horizontal:
        fig = go.Figure(go.Bar(y=labels, x=np.array(rates) * 100, orientation="h", **kw))
        fig.add_vline(x=avg * 100, line_dash="dash", annotation_text=t["avg_line"])
        fig.update_layout(yaxis=dict(autorange="reversed"), xaxis_title=t["rate_axis"])
    else:
        fig = go.Figure(go.Bar(x=labels, y=np.array(rates) * 100, **kw))
        fig.add_hline(y=avg * 100, line_dash="dash", annotation_text=t["avg_line"])
        fig.update_layout(yaxis_title=t["rate_axis"])
    fig.update_layout(title=title)
    return fig


# ----------------------------------------------------------------------------
# 1. Data dashboard (live, filterable)
# ----------------------------------------------------------------------------
def render_dashboard(bundle, lang, t):
    data = bundle["flights"]
    overall = data["delayed"].mean()
    st.subheader(t["dash_title"])
    st.caption(t["dash_sub"])

    with st.expander(t["filters"]):
        c1, c2, c3 = st.columns(3)
        f_air = c1.multiselect(t["f_airline"], sorted(data[AIR].unique()),
                               format_func=lambda c: fr.airline_label(c, lang))
        f_dest = c2.multiselect(t["f_dest"], sorted(data[DEST].unique()),
                                format_func=lambda c: fr.airport_label(c, lang))
        f_month = c3.multiselect(t["f_month"], sorted(data["month"].unique()),
                                 format_func=lambda m: MONTHS[lang][int(m) - 1])

    df = data
    if f_air:
        df = df[df[AIR].isin(f_air)]
    if f_dest:
        df = df[df[DEST].isin(f_dest)]
    if f_month:
        df = df[df["month"].isin(f_month)]
    if df.empty:
        st.warning(t["empty"])
        return

    rate = df["delayed"].mean()
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(t["kpi_flights"], f"{len(df):,}")
    k2.metric(t["kpi_rate"], f"{rate:.1%}",
              delta=None if len(df) == len(data) else f"{(rate - overall) * 100:+.1f}", delta_color="inverse")
    k3.metric(t["kpi_airlines"], df[AIR].nunique())
    k4.metric(t["kpi_dests"], df[DEST].nunique())

    # ---- key insights (computed from the filtered data) ----
    h = _rate_table(df, "hour", MIN_GROUP)
    d = _rate_table(df, "day_of_week", MIN_GROUP)
    a = _rate_table(df, AIR, MIN_AIRLINE)
    lines = []
    if len(h) >= 2:
        lines += [t["ins_hour_worst"].format(h=t["hr"].format(h=int(h["rate"].idxmax())), r=round(h["rate"].max() * 100)),
                  t["ins_hour_best"].format(h=t["hr"].format(h=int(h["rate"].idxmin())), r=round(h["rate"].min() * 100))]
    if len(d) >= 2:
        lines += [t["ins_day_worst"].format(d=DAYS[lang][int(d["rate"].idxmax())], r=round(d["rate"].max() * 100)),
                  t["ins_day_best"].format(d=DAYS[lang][int(d["rate"].idxmin())], r=round(d["rate"].min() * 100))]
    if len(a) >= 2:
        lines += [t["ins_air_worst"].format(a=fr.airline_label(a["rate"].idxmax(), lang), r=round(a["rate"].max() * 100)),
                  t["ins_air_best"].format(a=fr.airline_label(a["rate"].idxmin(), lang), r=round(a["rate"].min() * 100))]
    if lines:
        st.markdown(f"**{t['insights']}**\n\n" + "\n".join(f"- {x}" for x in lines))

    # ---- charts ----
    if len(h):
        show_chart(st, _layout(_rate_bar([t["hr"].format(h=int(x)) for x in h.index], h["rate"], h["flights"],
                                          rate, t["ch_hour"], t), 300))
    c1, c2 = st.columns(2)
    if len(d):
        show_chart(c1, _layout(_rate_bar([DAYS[lang][int(x)] for x in d.index], d["rate"], d["flights"],
                                          rate, t["ch_dow"], t)))
    m = _rate_table(df, "month", MIN_GROUP)
    if len(m):
        show_chart(c2, _layout(_rate_bar([MONTHS[lang][int(x) - 1] for x in m.index], m["rate"], m["flights"],
                                          rate, t["ch_month"], t)))

    c3, c4 = st.columns(2)
    if len(a):
        a = a.sort_values("rate", ascending=False).head(12)
        show_chart(c3, _layout(_rate_bar([fr.airline_label(x, lang) for x in a.index], a["rate"], a["flights"],
                                          rate, t["ch_air"], t, horizontal=True), 60 + 30 * len(a)))
    de = _rate_table(df, DEST, MIN_AIRLINE)
    if len(de):
        de = de.sort_values("rate", ascending=False).head(12)
        show_chart(c4, _layout(_rate_bar([fr.airport_label(x, lang) for x in de.index], de["rate"], de["flights"],
                                          rate, t["ch_dest"], t, horizontal=True), 60 + 30 * len(de)))

    z = df.pivot_table(index="day_of_week", columns="hour", values="delayed", aggfunc="mean")
    n = df.pivot_table(index="day_of_week", columns="hour", values="delayed", aggfunc="size")
    z = (z.where(n >= 10) * 100).reindex(range(7))
    heat = go.Figure(go.Heatmap(z=z.values, x=[t["hr"].format(h=int(c)) for c in z.columns],
                                y=[DAYS[lang][i] for i in z.index], colorscale=[[0, "#34d399"], [0.5, "#fbbf24"], [1, "#f87171"]],
                                colorbar=dict(title="%"), hoverongaps=False))
    heat.update_layout(title=t["ch_heat"], yaxis=dict(autorange="reversed"))
    show_chart(st, _layout(heat, 340))
    st.caption(t["min_note"].format(n=MIN_GROUP))


# ----------------------------------------------------------------------------
# 2. Model performance (from the analytics stored in the bundle)
# ----------------------------------------------------------------------------
def _binary_at(a, thr, fallback=None):
    """Confusion-matrix numbers at `thr`, read from the stored threshold table (no need to re-run the notebook)."""
    tt = a["threshold_table"]
    row = tt[(tt["threshold"] - thr).abs() < 1e-9]
    if row.empty:
        return fallback
    r = row.iloc[0]
    tn_, fp_, fn_, tp_ = int(r["TN"]), int(r["FP"]), int(r["FN"]), int(r["TP"])
    return {"threshold": float(thr), "tn": tn_, "fp": fp_, "fn": fn_, "tp": tp_,
            "precision": tp_ / max(tp_ + fp_, 1), "recall": tp_ / max(tp_ + fn_, 1),
            "specificity": tn_ / max(tn_ + fp_, 1)}


def render_model(bundle, lang, t):
    a = bundle["analytics"]
    crit = a["criteria"]
    st.subheader(t["model_title"])
    st.caption(f"{t['model_sub']}  ·  {bundle['model_name']}")
    if "traveler" in bundle:
        st.info(t["model_scope"].format(a=bundle["traveler"]["metrics"]["ROC-AUC"]))

    b = _binary_at(a, 0.5, a["binary"])          # standard 0.5 threshold, same as Phase 5
    m1, m2, m3, m4 = st.columns(4)
    m1.metric(t["m_auc"], f"{a['auc']:.3f}", help=t["m_ci"].format(lo=f"{a['auc_ci'][0]:.3f}", hi=f"{a['auc_ci'][1]:.3f}"))
    m2.metric(t["m_pr"], f"{a['pr_auc']:.3f}")
    m3.metric(t["m_prec"], f"{b['precision']:.2f}")
    m4.metric(t["m_rec"], f"{b['recall']:.2f}")

    ok_auc = a["auc"] >= crit["MIN_ROC_AUC"]
    ok_lift = a["lift_ci"][0] >= crit["MIN_LIFT_OVER_SIMPLE"]
    st.markdown(f"**{t['criteria']}**")
    show_table(st, pd.DataFrame({
        t["crit_col"]: [t["c_auc"].format(v=crit["MIN_ROC_AUC"]),
                        t["c_lift"].format(v=crit["MIN_LIFT_OVER_SIMPLE"], lo=f"{a['lift_ci'][0]:.3f}")],
        t["res_col"]: [f"{a['auc']:.3f}",
                       f"+{a['lift']:.3f}"],
    }), hide_index=True)
    (st.info if not (ok_auc and ok_lift) else st.success)(t["verdict_model"])

    # ---- extra descriptive analysis, written after the results were known (not a pass / fail criterion) ----
    st.markdown(f"**{t['extra_title']}**")
    st.caption(t["extra_note"])
    e1, e2 = st.columns(2)
    for col, name, summ in [(e1, t["extra_ops"], a["risk_summary"]),
                            (e2, t["extra_trav"], bundle.get("traveler", {}).get("risk_summary"))]:
        if summ is None:
            continue
        lo_, hi_ = float(summ.loc["Low", "actual_delay_rate"]), float(summ.loc["High", "actual_delay_rate"])
        col.metric(name, f"{(hi_ - lo_) * 100:.0f} {t['pts']}")
        col.caption(t["extra_line"].format(lo=round(lo_ * 100), hi=round(hi_ * 100)))

    st.markdown(f"**{t['tbl_models']}**")
    mt = a["models_table"].copy()
    mt.index = [t["baseline_name"] if i == "Simple baseline" else i for i in mt.index]
    show_table(st, mt.round(3))

    # ---- ROC and PR ----
    c1, c2 = st.columns(2)
    roc = go.Figure()
    roc.add_scatter(x=a["roc"]["fpr"], y=a["roc"]["tpr"], name=bundle["model_name"], line=dict(color=fr.BLUE))
    roc.add_scatter(x=a["roc_simple"]["fpr"], y=a["roc_simple"]["tpr"], name=t["baseline_name"], line=dict(color="#8fa3c4"))
    roc.add_scatter(x=[0, 1], y=[0, 1], name=t["chance"], line=dict(color="#e8eefc", dash="dash"))
    roc.update_layout(title=t["roc"], xaxis_title="FPR", yaxis_title="TPR", legend=dict(orientation="h", y=-0.25))
    show_chart(c1, _layout(roc, 360, legend=True))
    pr = go.Figure()
    pr.add_scatter(x=a["pr"]["rec"], y=a["pr"]["prec"], name=bundle["model_name"], line=dict(color=fr.BLUE))
    pr.add_scatter(x=a["pr_simple"]["rec"], y=a["pr_simple"]["prec"], name=t["baseline_name"], line=dict(color="#8fa3c4"))
    pr.add_hline(y=a["base_rate"], line_dash="dash", annotation_text=t["base_rate"])
    pr.update_layout(title=t["pr"], xaxis_title="Recall", yaxis_title="Precision", legend=dict(orientation="h", y=-0.25))
    show_chart(c2, _layout(pr, 360, legend=True))

    # ---- calibration and confusion matrix ----
    c3, c4 = st.columns(2)
    cal = go.Figure()
    cal.add_scatter(x=[0, 1], y=[0, 1], name=t["perfect"], line=dict(color="#e8eefc", dash="dash"))
    cal.add_scatter(x=a["calibration"]["pred"], y=a["calibration"]["obs"], mode="lines+markers",
                    name=bundle["model_name"], line=dict(color=fr.BLUE))
    cal.update_layout(title=t["calib"], xaxis_title="Predicted", yaxis_title="Observed",
                      legend=dict(orientation="h", y=-0.25))
    show_chart(c3, _layout(cal, 360, legend=True))
    c3.caption(t["calib_note"])

    # Main matrix = standard 0.5 threshold (as in Phase 5). The cost-based operating point is optional.
    b_main = b
    b_cost = a.get("binary_deployed")
    if b_cost is None and abs(bundle["threshold"] - 0.5) > 1e-9:
        old_b = a["binary"]
        b_cost = {**old_b, "threshold": float(bundle["threshold"])}
        b_cost.setdefault("specificity", old_b["tn"] / max(old_b["tn"] + old_b["fp"], 1))
    thr_main = b_main.get("threshold", bundle["threshold"])
    choice = b_main
    if b_cost is not None:
        pick = c4.radio(t["cm_pick"], [t["cm_std"].format(thr=f"{thr_main:.2f}"),
                                       t["cm_cost"].format(thr=f"{b_cost['threshold']:.2f}")],
                        horizontal=True, key="cm_threshold_pick")
        choice = b_main if pick == t["cm_std"].format(thr=f"{thr_main:.2f}") else b_cost
    thr_shown = choice.get("threshold", bundle["threshold"])
    zz = [[choice["tn"], choice["fp"]], [choice["fn"], choice["tp"]]]
    labels = [t["ontime"], t["delayed"]]
    txt = [[f"{v:,}<br>({v / max(sum(r), 1) * 100:.0f}%)" for v in r] for r in zz]
    cm = go.Figure(go.Heatmap(z=zz, x=labels, y=labels, text=txt,
                              texttemplate="%{text}", colorscale=[[0, "#0d1730"], [1, "#38bdf8"]], showscale=False))
    cm.update_layout(title=t["cm"].format(thr=f"{thr_shown:.2f}"), xaxis_title=t["predicted"], yaxis_title=t["actual"],
                     yaxis=dict(autorange="reversed"))
    show_chart(c4, _layout(cm, 360))
    spec = choice.get("specificity", choice["tn"] / max(choice["tn"] + choice["fp"], 1))
    c4.caption(t["cm_note"].format(thr=f"{thr_shown:.2f}", p=round(choice["precision"] * 100),
                                   r=round(choice["recall"] * 100), s=round(spec * 100)))

    # ---- cost by threshold ----
    tt = a["threshold_table"]
    cost = go.Figure()
    cost.add_scatter(x=tt["threshold"], y=tt["total cost"], name=t["model_cost"], mode="lines+markers", line=dict(color=fr.BLUE))
    cost.add_hline(y=a["naive_cost"]["all_delayed"], line_dash="dash", line_color=fr.COLORS["High"],
                   annotation_text=t["naive_delayed"])
    cost.add_hline(y=a["naive_cost"]["all_ontime"], line_dash="dash", line_color=fr.COLORS["Medium"],
                   annotation_text=t["naive_ontime"])
    cost.update_layout(title=t["cost"], xaxis_title=t["thr_axis"], yaxis_title=t["total_cost"])
    show_chart(st, _layout(cost, 340))
    st.caption(t["cost_note"].format(fa=crit["COST_FALSE_ALARM"], md=crit["COST_MISSED_DELAY"]))

    # ---- risk levels ----
    st.markdown(f"**{t['risk_tbl']}**")
    rs = a["risk_summary"]
    c5, c6 = st.columns([1, 1])
    rb = go.Figure(go.Bar(x=[t["levels"][l] for l in rs.index], y=rs["actual_delay_rate"] * 100,
                          marker_color=[fr.COLORS[l] for l in rs.index],
                          text=[f"{r * 100:.0f}%  (n={int(n):,})" for r, n in zip(rs["actual_delay_rate"], rs["flights"])]))
    rb.update_layout(yaxis_title=t["rate_axis"], yaxis_range=[0, 100])
    show_chart(c5, _layout(rb, 300))
    show = rs.rename(columns={"flights": t["flights_col"], "actual_delay_rate": t["rate_col"], "avg_probability": t["prob_col"]})
    show.index = [t["levels"][l] for l in show.index]
    show_table(c6, show.round(3))
    c6.caption(t["risk_note"])

    # ---- slices and importance ----
    c7, c8 = st.columns(2)
    bm = a["by_month"]
    if len(bm):
        fm = go.Figure(go.Bar(x=[MONTHS[lang][int(m) - 1] for m in bm["month"]], y=bm["ROC-AUC"],
                              marker_color=fr.BLUE, text=bm["ROC-AUC"].round(3)))
        fm.add_hline(y=crit["MIN_ROC_AUC"], line_dash="dash", annotation_text=str(crit["MIN_ROC_AUC"]))
        fm.update_layout(title=t["slice_month"], yaxis_range=[0.4, 0.9])
        show_chart(c7, _layout(fm, 320))
    ba = a["by_airline"]
    if len(ba):
        ba = ba.sort_values("ROC-AUC")
        fa_ = go.Figure(go.Bar(y=[fr.airline_label(x, lang) for x in ba["airline"]], x=ba["ROC-AUC"], orientation="h",
                               marker_color=fr.BLUE, text=ba["ROC-AUC"].round(3)))
        fa_.update_layout(title=t["slice_air"], xaxis_range=[0.4, 0.9])
        show_chart(c8, _layout(fa_, 60 + 30 * len(ba)))

    imp = a["importance"]
    if len(imp):
        imp = imp.sort_values()
        names = [FEATURE_NAMES.get(i, (i, i))[0 if lang == "ar" else 1] for i in imp.index]
        fi = go.Figure(go.Bar(y=names, x=imp.values, orientation="h", marker_color=fr.BLUE))
        fi.update_layout(title=t["importance"], xaxis_title="ΔROC-AUC")
        show_chart(st, _layout(fi, 60 + 30 * len(imp)))
        st.caption(t["imp_note"])


# ----------------------------------------------------------------------------
# 3. About
# ----------------------------------------------------------------------------
def render_about(bundle, lang, t):
    st.subheader(t["about_title"])
    st.markdown(f"**{t['about_crisp']}**")
    for name, desc in t["crisp"]:
        st.markdown(f"- **{name}**: {desc}")
    st.markdown(f"**{t['roadmap_title']}**")
    for name, desc in t["roadmap"]:
        st.markdown(f"- **{name}**: {desc}")
    st.markdown(f"**{t['about_limits']}**")
    st.markdown("\n".join(f"- {x}" for x in t["limits_list"]))
    st.caption(f"{t['versions']}: {bundle['versions']}")
