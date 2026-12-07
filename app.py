"""
رحلتك هتتأخر؟ | Will my flight be delayed?   (CRISP-DM Phase 6: Deployment)

Run from the project root:
    streamlit run app.py

Files that must sit together in the project root: app.py, flight_risk.py, dashboards.py, i18n.py
Data needed: Data/model_outputs/deployment_bundle.joblib (made by Notebooks/06_Deployment.ipynb)
"""
import datetime as dt
from pathlib import Path

import joblib
import plotly.graph_objects as go
import streamlit as st

import dashboards as dash
import flight_risk as fr
from i18n import TXT

st.set_page_config(page_title="رحلتك هتتأخر؟ | Flight Delay Risk", page_icon="✈️", layout="wide", initial_sidebar_state="collapsed")


@st.cache_resource
def load_bundle():
    here = Path(__file__).resolve().parent
    for folder in [here / "Data" / "model_outputs", here.parent / "Data" / "model_outputs",
                   here / "model_outputs", here]:
        f = folder / "deployment_bundle.joblib"
        if f.exists():
            return joblib.load(f), f
    return None, None


bundle, bundle_path = load_bundle()
if bundle is None:
    st.error("deployment_bundle.joblib not found. Run Notebooks/06_Deployment.ipynb (section 4) first.")
    st.stop()

# ---- top bar: brand, language (English is the default), page navigation -------------
PAGES = ["predict", "dash", "model", "about"]
bar_l, bar_r = st.columns([3, 1.4])
with bar_r:
    lang_choice = st.radio("Language / اللغة", ["English", "العربية"], index=0, horizontal=True, key="lang_choice",
                           label_visibility="collapsed")
lang = "ar" if lang_choice == "العربية" else "en"
t = TXT[lang]
with bar_l:
    st.markdown(f"<div class='brand'>✈️ {t['title']}</div><div class='brand-sub'>{t['eyebrow']}</div>",
                unsafe_allow_html=True)
page = st.radio("nav", PAGES, key="page", horizontal=True, label_visibility="collapsed",
                format_func=lambda k: t["tab_" + k])

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;800&display=swap');
:root { --bg:#070d1a; --panel:#0f1a33; --panel2:#0b1429; --line:#1e2d4a; --ink:#e8eefc; --mute:#8fa3c4; --teal:#2dd4bf; --red:#ef4444; }
html, body, .stApp, [data-testid="stSidebar"] { font-family: 'Cairo', sans-serif; }
.stApp { background: var(--bg); }
[data-testid="stSidebar"] { background: var(--panel2); border-inline-end: 1px solid var(--line); }
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2.6rem; max-width: 1250px; }
__RTL__

/* pill radios: language switch + page navigation */
.st-key-page [role="radiogroup"], .st-key-lang_choice [role="radiogroup"] { gap: 10px; flex-wrap: wrap; }
.st-key-lang_choice [role="radiogroup"] { justify-content: flex-end; }
.st-key-page label, .st-key-lang_choice label { background: var(--panel); border: 1px solid var(--line); border-radius: 999px;
padding: 8px 20px; cursor: pointer; }
.st-key-page label > div:first-child, .st-key-lang_choice label > div:first-child { display: none; }
.st-key-page label:has(input:checked), .st-key-lang_choice label:has(input:checked) { background: var(--red); border-color: var(--red); }
.st-key-page label:has(input:checked) p, .st-key-lang_choice label:has(input:checked) p { color: #fff; }
.st-key-page label p { font-weight: 600; }
/* sidebar */
.brand { font-size: 1.35rem; font-weight: 800; margin-top: 10px; letter-spacing: .3px; }
.brand-sub { color: var(--mute); font-size: .78rem; letter-spacing: 2px; margin-bottom: 4px; }
.side-lab { color: var(--mute); font-size: .78rem; letter-spacing: 2px; font-weight: 600; margin: 4px 0 6px; }
.status { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; margin: 8px 0;
  font-size: .9rem; color: var(--ink); }
.status.ok { background: rgba(52,211,153,.12); border-color: rgba(52,211,153,.35); }
[data-testid="stSidebar"] hr { border-color: var(--line); }

/* hero */
.hero { position: relative; overflow: hidden; border-radius: 28px; padding: 40px 44px; min-height: 280px;
  border: 1px solid #27406b; box-shadow: 0 0 0 1px rgba(45,212,191,.12), 0 30px 60px -30px rgba(0,0,0,.8);
  background:
    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='white' fill-opacity='.9' d='M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z'/></svg>") no-repeat __PLANE_POS__ / 150px,
    radial-gradient(ellipse at 88% 30%, rgba(255,190,120,.45) 0, rgba(190,120,150,.25) 28%, rgba(0,0,0,0) 60%),
    linear-gradient(__GRAD__, #08101f 0%, #0c1a33 45%, #2a3b5c 80%, #5b5878 100%); }
.hero .eyebrow, .eyebrow { color: var(--teal); letter-spacing: 3.5px; font-size: .8rem; font-weight: 700; text-transform: uppercase; }
.hero h1 { font-weight: 800; font-size: 3rem; margin: 10px 0 8px; color: #fff; line-height: 1.15; }
.hero p { font-size: 1.1rem; margin: 0 0 22px; max-width: 620px; color: #dbe5f7; }
.pill { display: inline-block; padding: 9px 20px; border-radius: 999px; font-weight: 700; font-size: .85rem; letter-spacing: 1.5px;
  color: var(--teal); background: rgba(45,212,191,.10); border: 1px solid rgba(45,212,191,.55); }

/* kpi cards */
.kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin: 10px 0 6px; }
.kpi { background: linear-gradient(160deg, #12203f, #0d1832); border: 1px solid var(--line); border-radius: 20px; padding: 18px 22px; }
.kpi .k { color: var(--mute); font-size: .95rem; }
.kpi .v { font-size: 2.3rem; font-weight: 600; color: #fff; line-height: 1.3; }
@media (max-width: 900px) { .kpis { grid-template-columns: repeat(2, 1fr); } }

/* data note */
.notice { margin: 16px 0 4px; padding: 14px 20px; border-radius: 16px; background: rgba(251,191,36,.08);
  border: 1px solid rgba(251,191,36,.35); border-inline-start: 6px solid #fbbf24; }
.notice b { display: block; margin-bottom: 2px; color: #fcd34d; }
.notice span { font-size: .95rem; color: #e7dcc0; }

/* result cards */
.card { border-radius: 22px; padding: 22px 24px; margin: 10px 0; border: 1px solid var(--line); border-inline-start: 10px solid;
  height: 100%; background: var(--panel); }
.card .lab { font-size: .8rem; color: var(--mute); font-weight: 600; letter-spacing: 1.5px; }
.card .lvl { font-size: 2.2rem; font-weight: 800; line-height: 1.2; }
.card .adv { font-size: 1.02rem; margin-top: 8px; font-weight: 600; color: var(--ink); }
.meter { position: relative; height: 12px; border-radius: 999px; margin: 18px 0 4px; }
.meter i { position: absolute; top: -5px; width: 6px; height: 22px; border-radius: 4px; background: #fff;
  box-shadow: 0 0 0 3px var(--panel); margin-inline-start: -3px; }
.meter-lab { display: flex; justify-content: space-between; font-size: .78rem; color: var(--mute); }
.small { color: var(--mute); font-size: .9rem; }

/* streamlit parts */
[data-testid="stMetric"] { background: linear-gradient(160deg, #12203f, #0d1832); border: 1px solid var(--line);
  border-radius: 18px; padding: 14px 18px; }
[data-testid="stExpander"] { background: var(--panel); border-radius: 14px; border: 1px solid var(--line); }
[data-baseweb="select"] > div, [data-baseweb="input"] > div { border-radius: 12px; }
h2, h3 { font-weight: 800; }
</style>
"""
rtl_css = (".stApp, .stMarkdown, label, [data-testid='stWidgetLabel'], [data-testid='stMetric'], [data-testid='stSidebar'], "
           ".hero, .notice, .card, .kpi, .status, .brand, .brand-sub { direction: rtl; text-align: right; }") if lang == "ar" else ""
CSS = "\n".join(l.strip() for l in CSS.splitlines() if l.strip())   # no blank/indented lines: keeps markdown from breaking the CSS
st.markdown(CSS.replace("__RTL__", rtl_css)
               .replace("__GRAD__", "260deg" if lang == "ar" else "100deg")
               .replace("__PLANE_POS__", "left 6% center" if lang == "ar" else "right 6% center"),
            unsafe_allow_html=True)


def hero_and_kpis():
    data = bundle["flights"]
    origin_chip = f" <span class='pill' style='margin-inline-start:8px;color:#dbe5f7;border-color:rgba(255,255,255,.35);background:rgba(255,255,255,.08)'>📍 {bundle['origin_label']}</span>" if bundle.get("origin_label") else ""
    st.markdown(f"""
<div class='hero'>
  <div class='eyebrow'>{t['eyebrow']}</div>
  <h1>{t['title']}</h1>
  <p>{t['hero_sub']}</p>
  <span class='pill'>{t['hero_btn']}</span>{origin_chip}
</div>
<div class='notice'><b>{t['demo_title']}</b><span>{t['demo_body']}</span></div>
<div class='eyebrow' style='margin:22px 0 4px;'>{t['kpi_head']}</div>
<div class='kpis'>
  <div class='kpi'><div class='k'>✈️ {t['kpi_flights']}</div><div class='v'>{len(data):,}</div></div>
  <div class='kpi'><div class='k'>⏱️ {t['kpi_rate']}</div><div class='v'>{data['delayed'].mean():.1%}</div></div>
  <div class='kpi'><div class='k'>🛫 {t['kpi_airlines']}</div><div class='v'>{data[fr.AIRLINE_COL].nunique()}</div></div>
  <div class='kpi'><div class='k'>📍 {t['kpi_dests']}</div><div class='v'>{data[fr.DEST_COL].nunique()}</div></div>
</div>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# Tab 1: predict (binary verdict + risk level)
# ----------------------------------------------------------------------------
def predict_view():
    tv = bundle["traveler"]
    b = tv["metrics"]

    dests = fr.destinations_by_popularity(bundle)
    c1, c2 = st.columns(2)
    dest = c1.selectbox(t["dest"], dests, format_func=lambda c: fr.airport_label(c, lang))
    airline = c2.selectbox(t["airline"], fr.airlines_for_destination(bundle, dest),
                           format_func=lambda c: fr.airline_label(c, lang))
    c3, c4 = st.columns(2)
    date = c3.date_input(t["date"], value=dt.date.today())
    hour = c4.selectbox(t["hour"], fr.hours_for_route(bundle, airline, dest),
                        format_func=lambda h: t["hr"].format(h=h))

    with st.expander(t["advanced"]):
        thr = st.slider(t["thr_label"], 0.10, 0.90, round(float(tv["threshold"]), 2), 0.01, help=t["thr_help"])

    p, level = fr.assess(bundle, airline, dest, date, hour)
    delayed = fr.verdict(p, thr)
    rate = round(tv["risk_rates"][level] * 100)
    v_color = fr.COLORS["High"] if delayed else fr.COLORS["Low"]
    v_soft = fr.SOFT["High"] if delayed else fr.SOFT["Low"]
    grad_dir = "to left" if lang == "ar" else "to right"

    r1, r2 = st.columns(2)
    r1.markdown(f"""
<div class="card" style="border-inline-start-color:{fr.COLORS[level]}; background:linear-gradient(180deg,#0f1a33 40%,{fr.SOFT[level]});">
  <div class="lab">{t['risk']}</div>
  <div class="lvl" style="color:{fr.COLORS[level]}">{t['levels'][level]}</div>
  <div class="meter" style="background:linear-gradient({grad_dir}, {fr.COLORS['Low']}, {fr.COLORS['Medium']}, {fr.COLORS['High']});"><i style="inset-inline-start:{min(max(p * 100, 2), 98):.0f}%"></i></div>
  <div class="meter-lab"><span>{t['levels']['Low']}</span><span>{t['levels']['High']}</span></div>
  <div class="adv">{t['advice'][level]}</div>
  <div class="small" style="margin-top:10px;">{t['past'].format(r=rate)}</div>
</div>""", unsafe_allow_html=True)
    r2.markdown(f"""
<div class="card" style="border-inline-start-color:{v_color}; background:linear-gradient(180deg,#0f1a33 40%,{v_soft});">
  <div class="lab">{t['verdict_title']}</div>
  <div class="lvl" style="color:{v_color}">{t['verdict_yes'] if delayed else t['verdict_no']}</div>
  <div class="small" style="margin-top:14px;">{t['verdict_note'].format(p=round(b['precision'] * 100), r=round(b['recall'] * 100))}</div>
</div>""", unsafe_allow_html=True)

    hist = fr.route_history(bundle, airline, dest)
    if hist:
        st.markdown(f"<div class='small'>{t['route'].format(a=fr.airline_label(airline, lang), r=round(hist['delay_rate'] * 100), n=hist['flights'])}</div>",
                    unsafe_allow_html=True)
    if not fr.month_is_covered(bundle, date):
        st.warning(t["newmonth"])

    # ---- best times + compare airlines side by side ----
    left, right = st.columns(2)
    with left:
        st.subheader(t["best"])
        prof = fr.day_profile(bundle, airline, dest, date)
        fig = go.Figure(go.Bar(
            x=[t["hr"].format(h=h) for h in prof["hour"]], y=(prof["p"] * 100).round(0),
            marker_color=[fr.COLORS[l] for l in prof["level"]],
            marker_line_color=[fr.INK if h == hour else "rgba(0,0,0,0)" for h in prof["hour"]], marker_line_width=2))
        fig.update_layout(height=300, margin=dict(t=10, b=10, l=10, r=10), yaxis_title="%", showlegend=False)
        dash.style(fig)
        dash.show_chart(st, fig)
        best = prof.loc[prof["p"].idxmin()]
        if best["hour"] != hour and best["p"] < p - 0.03:
            st.success(t["best_better"].format(h=t["hr"].format(h=int(best["hour"]))))
        else:
            st.success(t["best_ok"])
        st.caption(t["best_note"])
    with right:
        st.subheader(t["cmp"])
        cmp_df = fr.compare_airlines(bundle, dest, date, hour)
        if len(cmp_df) <= 1:
            st.info(t["cmp_one"])
        else:
            labels = [f"{fr.airline_label(a, lang)} - {t['hr'].format(h=h)}" for a, h in zip(cmp_df["airline"], cmp_df["hour"])]
            fig2 = go.Figure(go.Bar(x=(cmp_df["p"] * 100).round(0), y=labels, orientation="h",
                                    marker_color=[fr.COLORS[l] for l in cmp_df["level"]]))
            fig2.update_layout(height=max(300, 60 + 38 * len(cmp_df)), margin=dict(t=10, b=10, l=10, r=10),
                               xaxis_title="%", yaxis=dict(autorange="reversed"), showlegend=False)
            dash.style(fig2)
            dash.show_chart(st, fig2)
            st.caption(t["cmp_note"])

    st.markdown(f"<div class='small'>{t['disc']}<br>{t['limits']}</div>", unsafe_allow_html=True)
    with st.expander(t["tech"]):
        tm = tv["metrics"]
        st.write(f"Traveler model (inputs: airline, destination, hour, day of week) | Test ROC-AUC: **{tm['ROC-AUC']:.3f}** | PR-AUC: {tm['PR-AUC']:.3f}")
        st.write(f"Raw model score: {p:.3f} | decision threshold: {thr:.2f} | risk cutoffs: {tv['q1']:.2f} / {tv['q3']:.2f}")
        st.caption(f"Bundle: {bundle_path}")


if page == "predict":
    hero_and_kpis()
    st.markdown(f"<div class='eyebrow' style='margin:26px 0 8px;'>{t['tab_predict']}</div>", unsafe_allow_html=True)
    predict_view()
elif page == "dash":
    dash.render_dashboard(bundle, lang, t)
elif page == "model":
    dash.render_model(bundle, lang, t)
else:
    dash.render_about(bundle, lang, t)
