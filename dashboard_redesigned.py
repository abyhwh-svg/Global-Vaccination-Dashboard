"""Responsive Global Vaccination & Disease Dashboard.
Run: streamlit run dashboard_redesigned.py
Place this file in the same project folder as cleaned_data/ and datasets/.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Global Vaccination & Disease Dashboard", page_icon="🌍", layout="wide", initial_sidebar_state="collapsed")
# Streamlit may preserve Python imports after updating the repository.
import importlib as _locale_importlib
import network_language_names as _language_names
import network_language as _network_language
if _language_names.LANGUAGE_NAMES.get("hy", {}).get("he") != "եբրայերեն" or "hy" not in _network_language.LANGUAGES:
    _locale_importlib.invalidate_caches()
    _language_names = _locale_importlib.reload(_language_names)
    _network_language = _locale_importlib.reload(_network_language)
_ui_text = _network_language.language_menu()

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #030B1B 0%,
        #092444 45%,
        #07172E 75%,
        #03101F 100%
    );
    color: #E6F5FF;
}

h1, h2, h3, p, label {
    color: #E6F5FF !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(9, 39, 73, 0.65);
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""<style>
.block-container {padding-top:1rem;padding-bottom:1rem;max-width:1900px}
h1 {font-size:1.8rem!important;margin-bottom:.2rem!important}
h2,h3 {margin-top:.4rem!important}
[data-testid="stMetric"] {background:rgba(40,110,145,.12);border-radius:10px;padding:9px}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:14px}
@media(max-width:750px){.block-container{padding:0.6rem 0.6rem 1rem}h1{font-size:1.35rem!important}}
</style>""", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #030B1B 0%,
        #092444 45%,
        #07172E 75%,
        #03101F 100%
    );
    color: #E6F5FF;
}

h1, h2, h3, p, label {
    color: #E6F5FF !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(9, 39, 73, 0.65);
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)


# Complete syringe-and-germ cartoon for Streamlit.
# Replace ONLY the previous components.html cartoon block with this block.
import streamlit.components.v1 as components

components.html(r'''
<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}html,body{margin:0;background:transparent;overflow:hidden}
.stage{position:relative;width:100%;height:210px;overflow:hidden;background:transparent;pointer-events:none}
.actor{position:absolute;width:82px;height:98px;top:32px;will-change:left,top,transform,opacity}
.actor svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 3px 7px #10d7f955)}
.syringe{left:4%;animation:needle-route 18s linear infinite}
.germ{left:80%;animation:germ-route 18s linear infinite}
.syringe .barrel-green{transform-box:fill-box;transform-origin:center bottom;animation:fill-green 18s steps(1,end) infinite}
.syringe .look-happy{animation:show-happy-s 18s steps(1,end) infinite}
.syringe .look-search{animation:show-search-s 18s steps(1,end) infinite;opacity:0}
.syringe .look-win{animation:show-win-s 18s steps(1,end) infinite;opacity:0}
.germ .look-cheeky{animation:show-cheeky 18s steps(1,end) infinite}
.germ .look-shock{animation:show-shock 18s steps(1,end) infinite;opacity:0}
.germ .look-dizzy{animation:show-dizzy 18s steps(1,end) infinite;opacity:0}
.puff{position:absolute;left:80%;top:50px;font:35px system-ui;color:#b3f9eb;opacity:0;animation:puff-move 18s linear infinite}
@keyframes needle-route{
  0%,9%{left:4%;top:40px;transform:rotate(-12deg)}
  20%{left:27%;top:64px;transform:rotate(5deg)}
  29%{left:48%;top:30px;transform:rotate(-8deg)}
  35%{left:53%;top:48px;transform:rotate(12deg)}
  43%{left:38%;top:48px;transform:rotate(-12deg)}
  52%{left:57%;top:72px;transform:rotate(10deg)}
  60%{left:68%;top:62px;transform:rotate(-4deg)}
  66%,72%{left:72%;top:57px;transform:rotate(8deg)}
  82%{left:46%;top:35px;transform:rotate(-12deg)}
  100%{left:4%;top:40px;transform:rotate(-12deg)}
}
@keyframes germ-route{
  0%,9%{left:80%;top:40px;opacity:1;transform:scale(1) rotate(0)}
  20%{left:69%;top:80px;opacity:1;transform:scale(1) rotate(-14deg)}
  27%{left:76%;top:20px;opacity:1;transform:scale(1) rotate(15deg)}
  30%,37%{left:76%;top:20px;opacity:0;transform:scale(.1)}
  38%{left:26%;top:86px;opacity:0;transform:scale(.1)}
  40%{left:26%;top:86px;opacity:1;transform:scale(1.15) rotate(-15deg)}
  51%{left:70%;top:82px;opacity:1;transform:scale(1) rotate(15deg)}
  60%{left:78%;top:68px;opacity:1;transform:scale(.9)}
  66%{left:77%;top:64px;opacity:1;transform:scale(.7) rotate(20deg)}
  69%,73%{left:77%;top:64px;opacity:0;transform:scale(.05)}
  76%{left:22%;top:30px;opacity:0;transform:scale(.2)}
  79%{left:22%;top:30px;opacity:1;transform:scale(1.3) rotate(-20deg)}
  88%{left:64%;top:50px;opacity:1;transform:scale(1)}
  100%{left:80%;top:40px;opacity:1;transform:scale(1)}
}
@keyframes fill-green{0%,64%{opacity:0}65%,77%{opacity:.92}78%,100%{opacity:0}}
@keyframes show-happy-s{0%,28%{opacity:1}29%,44%{opacity:0}45%,62%{opacity:1}63%,78%{opacity:0}79%,100%{opacity:1}}
@keyframes show-search-s{0%,28%{opacity:0}29%,44%{opacity:1}45%,100%{opacity:0}}
@keyframes show-win-s{0%,62%{opacity:0}63%,78%{opacity:1}79%,100%{opacity:0}}
@keyframes show-cheeky{0%,24%{opacity:1}25%,38%{opacity:0}39%,49%{opacity:1}50%,79%{opacity:0}80%,100%{opacity:1}}
@keyframes show-shock{0%,24%{opacity:0}25%,38%{opacity:1}39%,49%{opacity:0}50%,70%{opacity:1}71%,100%{opacity:0}}
@keyframes show-dizzy{0%,70%{opacity:0}71%,79%{opacity:1}80%,100%{opacity:0}}
@keyframes puff-move{0%,27%{opacity:0;left:76%}29%{opacity:1;left:76%}33%{opacity:0;left:76%}34%,75%{opacity:0;left:22%}77%{opacity:1;left:22%}81%,100%{opacity:0;left:22%}}
@media(prefers-reduced-motion:reduce){.actor,.actor *, .puff{animation:none!important}.syringe{left:5%}.germ{left:80%}}
</style></head><body>
<div class="stage" aria-label="Playful animated syringe and germ chasing and hiding">
<div class="actor syringe"><svg viewBox="0 0 100 120" xmlns="http://www.w3.org/2000/svg" aria-label="Cartoon syringe">
  <g transform="rotate(32 50 60)">
   <rect x="32" y="24" width="36" height="72" rx="10" fill="#b9e9ff" stroke="#177cbd" stroke-width="4"/>
   <rect x="37" y="42" width="26" height="48" rx="5" fill="#ecffff"/>
   <rect class="barrel-green" x="37" y="42" width="26" height="48" rx="5" fill="#45e879" opacity="0"/>
   <rect x="27" y="16" width="46" height="10" rx="4" fill="#57b9e9" stroke="#177cbd" stroke-width="3"/>
   <rect x="45" y="3" width="10" height="15" rx="3" fill="#b9e9ff" stroke="#177cbd" stroke-width="3"/>
   <path d="M50 96 V111" stroke="#c6efff" stroke-width="6" stroke-linecap="round"/>
   <path d="M50 111 V118" stroke="#e8faff" stroke-width="2" stroke-linecap="round"/>
   <g class="look-happy"><ellipse cx="43" cy="52" rx="3" ry="5" fill="#173650"/><ellipse cx="57" cy="52" rx="3" ry="5" fill="#173650"/><path d="M41 65 Q50 75 59 65" fill="none" stroke="#173650" stroke-width="3" stroke-linecap="round"/></g>
   <g class="look-search"><path d="M38 46 L46 44 M54 44 L62 46" stroke="#173650" stroke-width="3"/><circle cx="43" cy="54" r="3" fill="#173650"/><circle cx="57" cy="54" r="3" fill="#173650"/><ellipse cx="50" cy="67" rx="4" ry="5" fill="#173650"/></g>
   <g class="look-win"><path d="M38 52 Q43 46 47 52 M53 52 Q57 46 62 52" fill="none" stroke="#173650" stroke-width="3"/><path d="M40 65 Q50 81 60 65" fill="#173650"/></g>
  </g></svg></div>
<div class="actor germ"><svg viewBox="0 0 100 110" xmlns="http://www.w3.org/2000/svg" aria-label="Cartoon spiky germ">
 <path d="M50 5 L59 17 L72 10 L75 25 L90 25 L85 39 L98 49 L85 58 L90 73 L75 75 L72 92 L59 85 L50 103 L41 85 L28 92 L25 75 L10 73 L15 58 L2 49 L15 39 L10 25 L25 25 L28 10 L41 17 Z" fill="#48e88c" stroke="#138a55" stroke-width="4" stroke-linejoin="round"/>
 <ellipse cx="34" cy="37" rx="11" ry="8" fill="#9bffc0" opacity=".55"/>
 <g class="look-cheeky"><ellipse cx="38" cy="45" rx="6" ry="8" fill="white"/><ellipse cx="62" cy="45" rx="6" ry="8" fill="white"/><circle cx="40" cy="46" r="3" fill="#173a2a"/><circle cx="64" cy="46" r="3" fill="#173a2a"/><path d="M35 65 Q50 79 65 62" fill="none" stroke="#173a2a" stroke-width="4" stroke-linecap="round"/></g>
 <g class="look-shock"><ellipse cx="38" cy="43" rx="9" ry="12" fill="white"/><ellipse cx="62" cy="43" rx="9" ry="12" fill="white"/><circle cx="39" cy="44" r="3" fill="#173a2a"/><circle cx="63" cy="44" r="3" fill="#173a2a"/><ellipse cx="50" cy="69" rx="7" ry="11" fill="#173a2a"/></g>
 <g class="look-dizzy"><path d="M31 38 L43 50 M43 38 L31 50 M57 38 L69 50 M69 38 L57 50" stroke="#173a2a" stroke-width="4" stroke-linecap="round"/><path d="M40 72 Q50 62 60 72" fill="none" stroke="#173a2a" stroke-width="4"/></g>
</svg></div><div class="puff">✧ ✦</div></div>
</body></html>
''', height=210, scrolling=False)


ROOT = Path(__file__).resolve().parent
SEARCH_DIRS = [ROOT / "cleaned_data", ROOT / "datasets", ROOT]

@st.cache_data(show_spinner=False)
def load_csv(keyword, preferred=None):
    paths = []
    for folder in SEARCH_DIRS:
        if folder.is_dir():
            paths.extend(folder.glob("*.csv"))
    if preferred:
        exact = [p for p in paths if p.name.lower() == preferred.lower()]
        paths = exact + [p for p in paths if p not in exact]
    for path in paths:
        if keyword in path.name.lower():
            try:
                return pd.read_csv(path, low_memory=False), path.name
            except Exception:
                pass
    return pd.DataFrame(), None

@st.cache_data(show_spinner=False)
def load_excel(keyword):
    for folder in SEARCH_DIRS:
        if folder.is_dir():
            for path in folder.glob("*.xlsx"):
                if keyword in path.name.lower():
                    try:
                        return pd.read_excel(path), path.name
                    except Exception:
                        pass
    return pd.DataFrame(), None

def canonical(df):
    """Normalize source headers without changing original files."""
    df = df.copy()
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    aliases = {
        "country": "name", "country_name": "name", "entity": "name",
        "iso3": "code", "iso_code": "code", "country_code": "code",
        "disease_name": "disease", "antigen_name": "antigen",
        "reported_cases": "cases", "number_of_cases": "cases",
        "vaccination_coverage": "coverage", "coverage_percent": "coverage",
        "incidence_rate": "incidence", "rate": "incidence",
    }
    for old, new in aliases.items():
        if old in df and new not in df:
            df = df.rename(columns={old:new})
    for col in ("year", "cases", "coverage", "incidence"):
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ("name", "disease", "code", "antigen"):
        if col in df:
            df[col] = df[col].astype("string").str.strip()
    return df

def plot_empty(message):
    st.info(message)

def line_panel(df, x, y, color=None, height=235, title=None):
    if df.empty or x not in df or y not in df:
        plot_empty("No data available for these filters.")
        return
    fig = px.line(df, x=x, y=y, color=color if color in df else None, markers=True, title=title)
    fig.update_layout(height=height, margin=dict(l=4,r=4,t=35 if title else 8,b=8), legend=dict(orientation="h",y=-.25), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})

def bar_panel(df, x, y, height=235, horizontal=False):
    if df.empty:
        plot_empty("No matching data.")
        return
    fig = px.bar(df, x=y if horizontal else x, y=x if horizontal else y, orientation="h" if horizontal else "v", color_discrete_sequence=["#56b8d2"])
    fig.update_layout(height=height, margin=dict(l=4,r=4,t=8,b=8), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})

cases, cases_source = load_csv("cases_incidence_merged", "cases_incidence_merged.csv")
if cases.empty:
    cases, cases_source = load_csv("reported-cases")
if cases.empty:
    cases, cases_source = load_csv("reported_cases")
coverage, coverage_source = load_csv("coverage")
if coverage.empty:
    coverage, coverage_source = load_excel("coverage")
incidence, incidence_source = load_csv("incidence-rate")
if incidence.empty:
    incidence, incidence_source = load_excel("incidence-rate")
cases, coverage, incidence = canonical(cases), canonical(coverage), canonical(incidence)

st.title(_ui_text("🌍 Global Vaccination & Disease Dashboard"))



st.caption(_ui_text("Interactive world view · disease surveillance · vaccination coverage"))
if cases.empty:
    st.error("No disease-case CSV found. Put dashboard_redesigned.py beside your cleaned_data folder containing cases_incidence_merged.csv, then refresh.")
    st.stop()
required = {"name", "disease", "year", "cases"}
if not required.issubset(cases.columns):
    st.error(f"Disease file '{cases_source}' needs columns {sorted(required)}. Found: {list(cases.columns)}")
    st.stop()

# Top filters: the only controls above the globe.
f1, f2, f3 = st.columns(3)
all_diseases = sorted(cases["disease"].dropna().unique().tolist())
all_years = sorted(cases["year"].dropna().astype(int).unique().tolist())
all_countries = sorted(cases["name"].dropna().unique().tolist())
with f1:
    chosen_diseases = st.multiselect(_ui_text("Disease"), all_diseases, placeholder="All diseases")
with f2:
    chosen_years = st.multiselect(_ui_text("Year"), all_years, placeholder="All years")
with f3:
    chosen_countries = st.multiselect(_ui_text("Location"), all_countries, placeholder="All locations")
filtered = cases.copy()
if chosen_diseases:
    filtered = filtered[filtered["disease"].isin(chosen_diseases)]
if chosen_years:
    filtered = filtered[filtered["year"].isin(chosen_years)]
if chosen_countries:
    filtered = filtered[filtered["name"].isin(chosen_countries)]
filtered = filtered.copy()
filtered["cases"] = filtered["cases"].fillna(0)

# Responsive layout: Streamlit columns stack on narrow screens.
left, middle, right = st.columns([1.05, 2.25, 1.05], gap="medium")
with middle:
    st.subheader(_ui_text("🌐 Global Disease Cases Map"))
    if "code" in filtered:
        country_cases = filtered.dropna(subset=["code"]).groupby(["code", "disease"], as_index=False)["cases"].sum()
        country_cases = country_cases[country_cases["code"].str.len()==3]
    else:
        country_cases = pd.DataFrame(columns=["code", "disease", "cases"])
    globe = go.Figure()
    if not country_cases.empty:
        globe.add_trace(go.Choropleth(locations=country_cases["code"], z=country_cases["cases"], locationmode="ISO-3", colorscale="Blues", marker_line_color="rgba(130,200,230,.35)", marker_line_width=.4, colorbar=dict(title="Cases", len=.65, thickness=10), hovertemplate="%{location}<br>Cases: %{z:,.0f}<extra></extra>"))
    globe.update_geos(projection_type="orthographic", showcoastlines=True, coastlinecolor="#6EDBFF", showland=True,
                      landcolor="#173C5B", showocean=True, oceancolor="#06182D", showlakes=True, lakecolor="#06182D",
                      bgcolor="rgba(0,0,0,0)")

    # Multicolored disease bubbles on the globe
    neon_colors = [
        "#FF00FF", "#00FFFF", "#39FF14", "#FFFF00",
        "#FF5F1F", "#FF1493", "#9D00FF", "#00FF7F",
        "#FF3131", "#00BFFF", "#FFD700", "#FF69B4"
    ]

    if not country_cases.empty:
        diseases = sorted(country_cases["disease"].dropna().unique())

        for i, disease in enumerate(diseases):
            disease_data = country_cases[
                country_cases["disease"] == disease
                ].copy()

            disease_data = disease_data[disease_data["cases"] > 0]

            if disease_data.empty:
                continue

            bubble_sizes = (
                    5 + 24 * (
                    disease_data["cases"] /
                    disease_data["cases"].max()
            ) ** 0.5
            )

            globe.add_trace(
                go.Scattergeo(
                    locations=disease_data["code"],
                    locationmode="ISO-3",
                    mode="markers",
                    marker=dict(
                        size=bubble_sizes,
                        color=neon_colors[i % len(neon_colors)],
                        opacity=0.45,
                        line=dict(color="white", width=0.5)
                    ),
                    text=[
                        f"{disease}<br>{cases:,.0f} cases"
                        for cases in disease_data["cases"]
                    ],
                    hovertemplate="%{location}<br>%{text}<extra></extra>",
                    name=str(disease),
                    showlegend=False
                )
            )

    # Glowing blue elliptical ring beneath the globe
    # Glowing levitation halo beneath the globe
    for width, opacity, spread in [
        (22, 0.06, 0.05),
        (14, 0.12, 0.03),
        (8, 0.30, 0.015),
        (3, 0.95, 0.0),
    ]:
        globe.add_shape(
            type="circle",
            xref="paper",
            yref="paper",
            x0=0.18 - spread,
            y0=0.015 - spread / 3,
            x1=0.82 + spread,
            y1=0.055 + spread / 3,
            line=dict(
                color=f"rgba(0, 230, 255, {opacity})",
                width=width
            ),
            fillcolor="rgba(0,0,0,0)",
            layer="below"
        )

    globe.update_layout(height=510, margin=dict(l=0,r=0,t=0,b=0), paper_bgcolor="rgba(0,0,0,0)", dragmode="pan")
    st.plotly_chart(globe, use_container_width=True, config={"scrollZoom":True, "displaylogo":False})
    st.caption(_ui_text("Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values."))
    a,b,c = st.columns(3)
    a.metric("Filtered records",f"{len(filtered):,}")
    b.metric("Reported cases",f"{filtered['cases'].sum():,.0f}")
    c.metric("Countries",f"{filtered['name'].nunique():,}")

with left:
    st.subheader(_ui_text("💉 Vaccination"))
    if coverage.empty or not {"name","year","coverage"}.issubset(coverage.columns):
        st.info(_ui_text("Vaccination coverage data not found or missing required columns."))
    else:
        v = coverage.copy()
        if chosen_countries: v = v[v["name"].isin(chosen_countries)]
        if chosen_years: v = v[v["year"].isin(chosen_years)]
        if "coverage_category" in v:
            official = v[v["coverage_category"].str.upper().eq("OFFICIAL")]
            if not official.empty: v = official
        with st.container(border=True):
            st.markdown("**Vaccination coverage over time**")
            if "antigen" in v:
                antigens = sorted(v["antigen"].dropna().unique().tolist())
                antigen = st.selectbox(_ui_text("Vaccine"), antigens, key="time_vaccine") if antigens else None
                if antigen: vtime = v[v["antigen"]==antigen]
                else: vtime = v
            else: vtime = v
            trend = vtime.groupby("year",as_index=False)["coverage"].mean().sort_values("year")
            line_panel(trend,"year","coverage",height=210)
        with st.expander(_ui_text("Compare vaccination coverage between countries")):
            countries_v = sorted(v["name"].dropna().unique().tolist())
            if len(countries_v)>=2:
                one = st.selectbox(_ui_text("First country"), countries_v, index=0, key="v_country_1")
                two = st.selectbox(_ui_text("Second country"), countries_v, index=1, key="v_country_2")
                subset = v[v["name"].isin([one,two])]
                if "antigen" in subset:
                    opts = sorted(subset["antigen"].dropna().unique().tolist())
                    if opts:
                        vac = st.selectbox(_ui_text("Vaccine to compare"),opts,key="v_compare_vaccine")
                        subset = subset[subset["antigen"]==vac]
                trend = subset.groupby(["year","name"],as_index=False)["coverage"].mean()
                line_panel(trend,"year","coverage","name")
                latest = subset.dropna(subset=["year","coverage"]).sort_values("year").groupby("name").tail(1)
                st.dataframe(latest[["name","year","coverage"]],hide_index=True,use_container_width=True)
            else: st.info(_ui_text("Select data containing at least two countries."))
        with st.expander(_ui_text("Compare regions")):
            region_col = next((x for x in ("region","who_region","un_region") if x in v),None)
            if region_col:
                regions = sorted(v[region_col].dropna().unique().tolist())
                chosen_regions = st.multiselect(_ui_text("Regions"),regions,default=regions[:2])
                r = v[v[region_col].isin(chosen_regions)].groupby(["year",region_col],as_index=False)["coverage"].mean()
                line_panel(r,"year","coverage",region_col)
            else: st.info(_ui_text("No region column in the vaccination dataset."))
        with st.expander(_ui_text("Latest vaccination coverage comparison")):
            latest = v.dropna(subset=["year","coverage"]).sort_values("year").groupby("name").tail(1).sort_values("coverage",ascending=False).head(15)
            bar_panel(latest,"name","coverage",height=300,horizontal=True)
        with st.expander(_ui_text("Vaccination coverage dataset")):
            st.dataframe(v.head(1000),use_container_width=True,hide_index=True)

with right:
    st.subheader(_ui_text("🦠 Disease"))
    with st.container(border=True):
        st.markdown("**Disease breakdown**")
        d = filtered.groupby("disease",as_index=False)["cases"].sum().sort_values("cases",ascending=False).head(12)
        bar_panel(d,"disease","cases",height=280,horizontal=True)
    with st.expander(_ui_text("Reported disease cases over time")):
        t = filtered.groupby("year",as_index=False)["cases"].sum().sort_values("year")
        line_panel(t,"year","cases")
    with st.expander(_ui_text("Selected country diseases over time")):
        c = filtered.groupby(["year","disease"],as_index=False)["cases"].sum()
        if len(c["disease"].unique())>12:
            top = filtered.groupby("disease")["cases"].sum().nlargest(12).index
            c = c[c["disease"].isin(top)]
        line_panel(c,"year","cases","disease",height=290)
    with st.expander(_ui_text("Disease incidence rate over time")):
        if "incidence" in filtered:
            i = filtered.groupby("year",as_index=False)["incidence"].mean()
            line_panel(i,"year","incidence")
        elif not incidence.empty and {"year","incidence"}.issubset(incidence.columns):
            i = incidence.copy()
            if chosen_countries and "name" in i: i=i[i["name"].isin(chosen_countries)]
            if chosen_diseases and "disease" in i: i=i[i["disease"].isin(chosen_diseases)]
            if chosen_years: i=i[i["year"].isin(chosen_years)]
            line_panel(i.groupby("year",as_index=False)["incidence"].mean(),"year","incidence")
        else: st.info(_ui_text("No incidence-rate column available."))

st.divider()
with st.expander(_ui_text("📊 Dataset overview, filtered records and data preview")):
    a,b,c=st.columns(3)
    a.metric("All records",f"{len(cases):,}")
    b.metric("Filtered records",f"{len(filtered):,}")
    c.metric("Diseases",f"{filtered['disease'].nunique():,}")
    st.dataframe(filtered.head(1000),use_container_width=True,hide_index=True)
    st.download_button(_ui_text("Download filtered records (CSV)"),data=filtered.to_csv(index=False).encode("utf-8"),file_name="filtered_disease_records.csv",mime="text/csv")
with st.expander(_ui_text("ℹ️ Data sources and interpretation")):
    st.write(f"Disease cases: {cases_source or 'not found'}; coverage: {coverage_source or 'not found'}; incidence: {incidence_source or 'not found'}.")
    st.caption(_ui_text("Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination."))
