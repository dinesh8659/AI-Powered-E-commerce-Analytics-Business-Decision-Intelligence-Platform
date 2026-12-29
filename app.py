import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pydeck as pdk
from datetime import datetime

# ------------------------------------------------------------
# Olist | E-commerce Intelligence
# Dark glass dashboard | Run with: streamlit run app.py
# ------------------------------------------------------------

st.set_page_config(
    page_title="Olist | E-commerce Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Theme ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #07111f;
        --panel: rgba(15, 29, 49, .88);
        --panel2: rgba(19, 38, 63, .82);
        --line: rgba(148, 181, 220, .16);
        --text: #edf4ff;
        --muted: #91a6c2;
        --blue: #638cff;
        --cyan: #45d6e8;
        --purple: #a78bfa;
        --green: #39d6a0;
    }
    html, body, .stApp, [data-testid="stAppViewContainer"] {
        background:
          radial-gradient(ellipse at 12% 0%, rgba(52,104,210,.20), transparent 34%),
          radial-gradient(ellipse at 92% 10%, rgba(116,78,205,.16), transparent 30%),
          linear-gradient(145deg, #07111f 0%, #0a1728 52%, #081321 100%);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }
    [data-testid="stHeader"] { background: rgba(7,17,31,.72); }
    [data-testid="stToolbar"] { right: 1rem; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10,23,40,.98), rgba(8,18,32,.98));
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1.25rem; }
    [data-testid="stSidebar"] * { color: #dce8f8; }
    [data-testid="stSidebar"] .stRadio [role="radiogroup"] { gap: 8px; }
    [data-testid="stSidebar"] .stRadio [role="radiogroup"] label {
        background: rgba(255,255,255,.035);
        border: 1px solid var(--line);
        border-radius: 12px;
        padding: 10px 12px;
        transition: .2s ease;
    }
    [data-testid="stSidebar"] .stRadio [role="radiogroup"] label:hover {
        background: rgba(99,140,255,.13);
        border-color: rgba(99,140,255,.45);
    }
    [data-testid="stSidebar"] .stRadio [role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(110deg, rgba(67,105,205,.34), rgba(48,177,204,.13));
        border-color: rgba(99,140,255,.55);
    }
    [data-testid="stSidebar"] .stRadio [role="radiogroup"] label p { color: #eaf2ff !important; }
    .block-container { max-width: 1540px; padding-top: 1.7rem; padding-bottom: 3rem; }
    h1,h2,h3,h4,h5,h6 { color: #f0f6ff !important; font-family: 'Manrope', sans-serif !important; letter-spacing: -.035em; }
    p, label, .stMarkdown, [data-testid="stMarkdownContainer"], [data-testid="stCaptionContainer"] {
        color: #d6e2f2;
    }
    [data-testid="stCaptionContainer"] { color: #91a6c2 !important; }
    .brand { font: 800 1.45rem 'Manrope',sans-serif; letter-spacing:-.06em; color:#f2f7ff; margin-bottom:2px; }
    .brand-mark {
        display:inline-flex; width:31px; height:31px; align-items:center; justify-content:center;
        border-radius:10px; color:white; background:linear-gradient(135deg,#638cff,#45d6e8);
        margin-right:8px; box-shadow:0 7px 22px rgba(69,140,255,.28);
    }
    .side-caption { color:#7189a8 !important; font-size:.68rem; text-transform:uppercase; letter-spacing:.16em; font-weight:800; margin:1.55rem 0 .65rem; }
    .hero {
        position:relative; overflow:hidden; border:1px solid rgba(148,181,220,.19); border-radius:24px;
        padding:29px 32px; background:linear-gradient(115deg,rgba(18,39,66,.94),rgba(17,31,54,.78));
        box-shadow:0 18px 55px rgba(0,0,0,.20); margin-bottom:4px;
    }
    .hero:after { content:""; position:absolute; width:260px; height:260px; border-radius:50%; right:3%; top:-145px;
        background:radial-gradient(circle,rgba(69,214,232,.18),transparent 68%); }
    .eyebrow,.section-kicker { color:#70a2ff !important; text-transform:uppercase; font-size:.68rem; font-weight:800; letter-spacing:.16em; }
    .hero-title { font:800 clamp(1.8rem,3vw,2.55rem)/1.12 'Manrope',sans-serif; letter-spacing:-.055em; color:#f3f7ff; margin:9px 0; }
    .hero-copy { color:#a9bdd6; font-size:.95rem; max-width:760px; }
    .hero-chip { display:inline-block; margin-top:16px; border:1px solid rgba(112,162,255,.24); background:rgba(99,140,255,.10);
        color:#c8d9f5; border-radius:999px; padding:7px 12px; font-size:.72rem; font-weight:700; letter-spacing:.04em; }
    .section-kicker { margin:27px 0 5px; }
    .section-title { font:800 1.38rem 'Manrope',sans-serif; color:#edf4ff; letter-spacing:-.04em; margin-bottom:3px; }
    .section-copy { color:#91a6c2; font-size:.84rem; margin-bottom:14px; }
    .metric {
        min-height:130px; padding:17px 18px; border-radius:17px; border:1px solid rgba(148,181,220,.17);
        background:linear-gradient(145deg,rgba(22,43,70,.90),rgba(13,29,49,.86));
        box-shadow:0 10px 30px rgba(0,0,0,.16); transition:transform .2s ease,border-color .2s ease;
    }
    .metric:hover { transform:translateY(-3px); border-color:rgba(99,140,255,.42); }
    .metric-label { color:#91a6c2; font-size:.72rem; font-weight:800; letter-spacing:.08em; }
    .metric-value { font:800 clamp(1.45rem,2.2vw,1.95rem) 'Manrope',sans-serif; color:#f0f6ff; margin:10px 0 5px; letter-spacing:-.05em; }
    .metric-note { color:#8299b6; font-size:.72rem; }
    .panel {
        background:linear-gradient(145deg,rgba(19,39,65,.90),rgba(12,27,46,.88));
        border:1px solid rgba(148,181,220,.16); border-radius:18px; padding:18px 20px;
        box-shadow:0 10px 30px rgba(0,0,0,.14); min-height:105px;
    }
    .panel-title { color:#eaf2ff; font-weight:800; font-size:.95rem; margin-bottom:6px; }
    .panel-copy { color:#9bb0ca; font-size:.82rem; line-height:1.55; }
    .insight { border-left:3px solid #638cff; background:linear-gradient(100deg,rgba(55,91,161,.22),rgba(17,35,59,.55));
        border-radius:0 12px 12px 0; padding:12px 15px; color:#c3d4eb; margin:9px 0; font-size:.84rem; }
    .footer { color:#657d9b !important; text-align:center; font-size:.72rem; padding-top:28px; }
    div.stButton > button {
        border:1px solid rgba(118,157,255,.35); border-radius:11px; padding:.58rem 1rem;
        color:#f5f8ff !important; font-weight:700; background:linear-gradient(110deg,#426bd0,#277f9c);
        box-shadow:0 8px 18px rgba(34,103,170,.20);
    }
    div.stButton > button:hover { border-color:#70a2ff; color:white !important; }
    div.stButton > button p, div.stButton > button span { color:white !important; }
    .stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"] > div,
    .stNumberInput input,[data-testid="stChatInput"] textarea {
        color:#edf4ff !important; background:#10233b !important; border-color:rgba(148,181,220,.22) !important;
    }
    /* Keep Streamlit's fixed chat-input area inside the dark app theme. */
    [data-testid="stBottom"] {
        background: linear-gradient(180deg, rgba(7,17,31,0), #081321 28%) !important;
    }
    [data-testid="stBottom"] > div {
        background: transparent !important;
    }
    [data-testid="stChatInput"] {
        background: #10233b !important;
        border: 1px solid rgba(148,181,220,.22) !important;
        border-radius: 14px !important;
    }
    [data-testid="stChatInput"] > div {
        background: transparent !important;
    }
    [data-testid="stChatInput"] textarea {
        background: transparent !important;
        color: #edf4ff !important;
        -webkit-text-fill-color: #edf4ff !important;
        caret-color: #45d6e8 !important;
    }
    /* Streamlit chat input uses nested BaseWeb wrappers; style those too. */
    [data-testid="stChatInput"] form,
    [data-testid="stChatInput"] [data-baseweb="textarea"],
    [data-testid="stChatInput"] [data-baseweb="base-input"],
    [data-testid="stChatInput"] [data-baseweb="input"],
    [data-testid="stChatInput"] [data-testid="stChatInputSubmitButton"] {
        background: #10233b !important;
        background-color: #10233b !important;
        color: #edf4ff !important;
        border-color: rgba(148,181,220,.28) !important;
        box-shadow: none !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #91a6c2 !important;
        -webkit-text-fill-color: #91a6c2 !important;
        opacity: 1 !important;
    }
    [data-testid="stChatInput"] button svg {
        fill: #edf4ff !important;
        color: #edf4ff !important;
    }
    [data-testid="stChatMessage"] { background:rgba(17,36,60,.75); border:1px solid var(--line); border-radius:14px; }
    [data-testid="stChatMessage"] p { color:#e2ecf9 !important; }
    [data-testid="stAlert"] { background:rgba(20,43,70,.9); border:1px solid var(--line); }
    [data-testid="stAlert"] p { color:#e2ecf9 !important; }
    hr { border-color:rgba(148,181,220,.15); }
    [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:12px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Helpers ----------
def hero(title, description, chip):
    st.markdown(
        f'<div class="hero"><div class="eyebrow">OLIST / BUSINESS INTELLIGENCE</div>'
        f'<div class="hero-title">{title}</div><div class="hero-copy">{description}</div>'
        f'<span class="hero-chip">{chip}</span></div>',
        unsafe_allow_html=True,
    )


def section_heading(kicker, title, copy):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div>'
        f'<div class="section-copy">{copy}</div>',
        unsafe_allow_html=True,
    )


def metric_card(label, value, note):
    st.markdown(
        f'<div class="metric"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True,
    )


def panel(title, copy):
    st.markdown(
        f'<div class="panel"><div class="panel-title">{title}</div>'
        f'<div class="panel-copy">{copy}</div></div>',
        unsafe_allow_html=True,
    )


def brl(value, compact=False):
    if pd.isna(value):
        return "—"
    if compact:
        if abs(value) >= 1_000_000:
            return f"R${value / 1_000_000:.2f}M"
        if abs(value) >= 1_000:
            return f"R${value / 1_000:.1f}K"
    return f"R${value:,.2f}"


def dark_chart(fig, height=340):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#c6d6ea", size=11),
        margin=dict(l=12, r=12, t=42, b=12),
        title=dict(font=dict(color="#edf4ff", size=14), x=0.02),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#a9bdd6")),
        xaxis=dict(gridcolor="rgba(148,181,220,.10)", zerolinecolor="rgba(148,181,220,.10)", tickfont=dict(color="#91a6c2")),
        yaxis=dict(gridcolor="rgba(148,181,220,.10)", zerolinecolor="rgba(148,181,220,.10)", tickfont=dict(color="#91a6c2")),
    )
    return fig


def geo_average(geo):
    """One representative coordinate per postal-code prefix."""
    required = {"geolocation_zip_code_prefix", "geolocation_lat", "geolocation_lng"}
    if not required.issubset(geo.columns):
        return pd.DataFrame(columns=["zip_prefix", "lat", "lng"])
    g = geo[list(required)].copy()
    g["geolocation_lat"] = pd.to_numeric(g["geolocation_lat"], errors="coerce")
    g["geolocation_lng"] = pd.to_numeric(g["geolocation_lng"], errors="coerce")
    g = g.dropna(subset=["geolocation_lat", "geolocation_lng"])
    g = g.groupby("geolocation_zip_code_prefix", as_index=False).agg(
        lat=("geolocation_lat", "mean"), lng=("geolocation_lng", "mean")
    )
    return g.rename(columns={"geolocation_zip_code_prefix": "zip_prefix"})


def with_geo(base, zip_column, geo_avg):
    if base.empty or zip_column not in base.columns or geo_avg.empty:
        return pd.DataFrame()
    out = base.copy()
    out[zip_column] = pd.to_numeric(out[zip_column], errors="coerce")
    out = out.merge(geo_avg, left_on=zip_column, right_on="zip_prefix", how="left")
    return out.dropna(subset=["lat", "lng"])


def map_layer(df, color, radius=1800, opacity=0.65):
    map_data = df.dropna(subset=["lng", "lat"]).copy()

    return pdk.Layer(
        "ScatterplotLayer",
        data=map_data,
        get_position="[lng, lat]",
        get_fill_color=color,
        get_radius=radius,
        radius_min_pixels=3,
        radius_max_pixels=24,
        get_line_color=[210, 230, 255, 120],
        line_width_min_pixels=1,
        opacity=opacity,
        pickable=True,
        auto_highlight=True,
    )


def map_view(df, lat_col="lat", lng_col="lng"):
    default_lat, default_lng = -14.2, -51.9

    if df.empty or lat_col not in df.columns or lng_col not in df.columns:
        return pdk.ViewState(
            latitude=default_lat, longitude=default_lng, zoom=3.1
        )

    coords = df[[lat_col, lng_col]].copy()
    coords[lat_col] = pd.to_numeric(coords[lat_col], errors="coerce")
    coords[lng_col] = pd.to_numeric(coords[lng_col], errors="coerce")
    coords = coords.dropna()

    if coords.empty:
        return pdk.ViewState(
            latitude=default_lat, longitude=default_lng, zoom=3.1
        )

    latitude = float(coords[lat_col].mean())
    longitude = float(coords[lng_col].mean())

    lat_span = float(coords[lat_col].max() - coords[lat_col].min())
    lng_span = float(coords[lng_col].max() - coords[lng_col].min())
    span = max(lat_span, lng_span)

    if span < 0.01:
        zoom = 9
    else:
        zoom = max(3.1, min(9, float(np.log2(360 / span) - 2)))

    return pdk.ViewState(
        latitude=latitude,
        longitude=longitude,
        zoom=zoom,
        pitch=0
    )


# ---------- Load and clean source data ----------
@st.cache_data(show_spinner="Loading and preparing Olist datasets...")
def get_project_data():
    """Load, clean and prepare the shared analytical tables once per app cache."""
    from src.data.load_data import load_data
    from src.data.clean_data import clean_data

    source = clean_data(load_data(), copy_tables=False)
    customers = source["customers"]
    orders = source["orders"]
    items = source["order_items"]
    products = source["products"]
    sellers = source["sellers"]
    reviews = source["reviews"]
    geo = source["geolocation"]
    payments = source["payments"]

    for col in ["order_purchase_timestamp", "order_delivered_customer_date", "order_estimated_delivery_date"]:
        if col in orders:
            orders[col] = pd.to_datetime(orders[col], errors="coerce")
    for col in ["price", "freight_value"]:
        if col in items:
            items[col] = pd.to_numeric(items[col], errors="coerce")
    if "review_score" in reviews:
        reviews["review_score"] = pd.to_numeric(reviews["review_score"], errors="coerce")

    delivered = orders.loc[orders["order_status"].eq("delivered")].copy()
    delivered = delivered.dropna(subset=["order_id"])
    delivered["delivery_days"] = (
        delivered["order_delivered_customer_date"] - delivered["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400
    delivered["is_late"] = (
        delivered["order_delivered_customer_date"] > delivered["order_estimated_delivery_date"]
    )
    delivered["purchase_month"] = delivered["order_purchase_timestamp"].dt.to_period("M").dt.to_timestamp()

    delivered_items = items.merge(
        delivered[["order_id", "customer_id", "purchase_month", "is_late"]],
        on="order_id", how="inner"
    )
    delivered_items["item_sales"] = delivered_items["price"].fillna(0)
    delivered_items["freight_value"] = delivered_items["freight_value"].fillna(0)

    customer_orders = delivered.groupby("customer_id").agg(
        order_count=("order_id", "nunique"),
        first_purchase=("order_purchase_timestamp", "min"),
        last_purchase=("order_purchase_timestamp", "max"),
    ).reset_index()
    customer_spend = delivered_items.groupby("customer_id", as_index=False).agg(
        item_spend=("item_sales", "sum"),
        item_count=("order_item_id", "count"),
    )
    customer_summary = customer_orders.merge(customer_spend, on="customer_id", how="left")
    customer_summary["customer_type"] = np.where(
        customer_summary["order_count"] > 1, "Repeat", "One-time"
    )

    geo_avg = geo_average(geo)
    customer_geo_base = customers[
        ["customer_id", "customer_zip_code_prefix", "customer_state"]
    ].drop_duplicates("customer_id")
    customer_geo = with_geo(customer_geo_base, "customer_zip_code_prefix", geo_avg)
    seller_geo_base = sellers[
        ["seller_id", "seller_zip_code_prefix", "seller_state"]
    ].drop_duplicates("seller_id")
    seller_geo = with_geo(seller_geo_base, "seller_zip_code_prefix", geo_avg)

    order_customer = delivered.merge(
        customers[["customer_id", "customer_zip_code_prefix", "customer_state"]],
        on="customer_id", how="left"
    )
    order_customer = order_customer.merge(
        customer_geo[["customer_id", "lat", "lng"]].rename(
            columns={"lat": "customer_lat", "lng": "customer_lng"}
        ),
        on="customer_id", how="left"
    )
    item_geo = delivered_items.merge(
        sellers[["seller_id", "seller_zip_code_prefix", "seller_state"]],
        on="seller_id", how="left"
    )
    item_geo = item_geo.merge(
        products[["product_id", "product_category_name"]],
        on="product_id", how="left"
    )
    item_geo = item_geo.merge(
        customers[["customer_id", "customer_state"]],
        on="customer_id", how="left"
    )

    return {
        "customers": customers, "orders": orders, "items": items,
        "products": products, "sellers": sellers, "reviews": reviews,
        "payments": payments, "delivered": delivered,
        "delivered_items": delivered_items, "customer_summary": customer_summary,
        "geo_avg": geo_avg, "customer_geo": customer_geo,
        "seller_geo": seller_geo, "order_customer": order_customer,
        "item_geo": item_geo,
    }


try:
    data = get_project_data()
except Exception as exc:
    st.error("The Olist datasets could not be loaded.")
    st.code(str(exc))
    st.info("Check that the nine CSV files are inside the project's Data/ folder.")
    st.stop()

customers = data["customers"]
orders = data["orders"]
items = data["items"]
products = data["products"]
sellers = data["sellers"]
reviews = data["reviews"]
payments = data["payments"]
delivered = data["delivered"]
delivered_items = data["delivered_items"]
customer_summary = data["customer_summary"]
geo_avg = data["geo_avg"]
customer_geo = data["customer_geo"]
seller_geo = data["seller_geo"]
order_customer = data["order_customer"]
item_geo = data["item_geo"]

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown('<div class="brand"><span class="brand-mark">◈</span>olist<span style="color:#638cff">.</span></div>', unsafe_allow_html=True)
    st.caption("E-COMMERCE INTELLIGENCE")
    st.markdown('<div class="side-caption">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio(
        "Main navigation",
        ["Business Overview", "Customer Insights", "AI Recommendations", "AI Business Assistant"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown('<div class="side-caption">PROJECT STATUS</div>', unsafe_allow_html=True)
    st.markdown("**Dataset**  \nBrazilian Olist marketplace")
    st.markdown("**Analysis period**  \n2016–2018")
    st.markdown("---")
    st.markdown('<div class="side-caption">TECH STACK & SKILLS</div>', unsafe_allow_html=True)

    st.markdown("**Programming**  \nPython")

    st.markdown("**Data Analysis & Processing**  \nPandas · NumPy · EDA · Data cleaning · Preprocessing")

    st.markdown("**Database & Querying**  \nSQL · PostgreSQL")

    st.markdown("**Dashboard & Visualisation**  \nStreamlit · Plotly · PyDeck · KPI reporting")

    st.markdown("**Generative AI**  \nGroq API · GPT-OSS-20B · LLM integration · Natural-language business analysis")

    st.markdown("**Business Analytics**  \nSales analysis · Customer segmentation · RFM · Retention · Delivery performance · Review analysis")

    st.markdown("**Additional Skills**  \nGeospatial analysis · Business insights · Evidence-based recommendations · Data storytelling")

    st.markdown("**Development Tools**  \nGit · GitHub · VS Code · Python-dotenv")

    st.caption("PostgreSQL and SQL were used/explored in the wider project workflow. The deployed app currently loads CSV files with Pandas.")

    st.markdown("---")

    st.caption("OLIST ANALYTICS · PORTFOLIO PROJECT")

# ---------- Business Overview ----------
if page == "Business Overview":
    hero(
        "Understand your business.<br>See what moves it forward.",
        "A clear view of marketplace sales, delivery performance and customer experience — calculated from the Olist source data.",
        "● BUSINESS OVERVIEW  ·  DATASET: 2016–2018",
    )
    total_orders = delivered["order_id"].nunique()
    total_sales = delivered_items["item_sales"].sum()
    on_time = int((~delivered["is_late"].fillna(False)).sum())
    avg_delivery = delivered["delivery_days"].mean()
    review_join = reviews.merge(delivered[["order_id", "is_late"]], on="order_id", how="inner")
    avg_review = review_join["review_score"].mean()

    section_heading("AT A GLANCE", "Marketplace performance", "Core indicators calculated from delivered orders.")
    cols = st.columns(4)
    metrics = [
        ("DELIVERED ORDERS", f"{total_orders:,.0f}", "Orders with delivered status"),
        ("ITEM SALES", brl(total_sales, True), "Product value; freight excluded"),
        ("ON-TIME DELIVERY", f"{on_time / total_orders:.1%}" if total_orders else "—", f"{on_time:,} of {total_orders:,} orders"),
        ("AVERAGE REVIEW", f"{avg_review:.2f} / 5" if pd.notna(avg_review) else "—", "Reviews linked to delivered orders"),
    ]
    for col, metric in zip(cols, metrics):
        with col:
            metric_card(*metric)

    section_heading("SALES PERFORMANCE", "Monthly sales and order trends", "Item sales are not profit or accounting net revenue.")
    monthly = delivered_items.groupby("purchase_month").agg(
        item_sales=("item_sales", "sum"), orders=("order_id", "nunique")
    ).reset_index().dropna(subset=["purchase_month"])
    if not monthly.empty:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=monthly["purchase_month"], y=monthly["item_sales"], name="Item sales", marker_color="#638cff"))
        fig.add_trace(go.Scatter(x=monthly["purchase_month"], y=monthly["orders"], name="Delivered orders", yaxis="y2", line=dict(color="#45d6e8", width=3)))
        fig.update_layout(
            title="Monthly item sales and delivered orders",
            yaxis=dict(title="Item sales (R$)", gridcolor="rgba(148,181,220,.1)"),
            yaxis2=dict(title="Orders", overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h", y=1.12),
        )
        st.plotly_chart(dark_chart(fig, 380), use_container_width=True)

    section_heading("BUSINESS SIGNALS", "What stands out", "Observed patterns to investigate; not causal conclusions.")
    c1, c2 = st.columns(2)
    with c1:
        late_reviews = review_join.loc[review_join["is_late"].eq(True), "review_score"].mean()
        ontime_reviews = review_join.loc[review_join["is_late"].eq(False), "review_score"].mean()
        panel("Delivery & experience", f"Average review score was {ontime_reviews:.2f}/5 for orders marked on time and {late_reviews:.2f}/5 for late orders. This is an association, not proof of causation.")
    with c2:
        peak = monthly.loc[monthly["item_sales"].idxmax()] if not monthly.empty else None
        if peak is not None:
            panel("Peak sales month", f"{peak['purchase_month']:%B %Y} recorded {peak['orders']:,.0f} delivered orders and {brl(peak['item_sales'])} in item sales.")
        else:
            panel("Peak sales month", "There is not enough dated delivered-order data to calculate a peak month.")

# ---------- Customer Insights ----------
elif page == "Customer Insights":
    hero(
        "Know your customers.<br>Find opportunities to grow.",
        "Explore customer geography, purchasing behaviour, customer value, delivery experience and product demand across the Brazilian marketplace.",
        "● CUSTOMER INSIGHTS  ·  GEOGRAPHY / SEGMENTATION / RETENTION",
    )

    # Interactive filters
    section_heading("EXPLORE THE DATA", "Customer insight filters", "Filters apply to the charts and maps where the underlying fields are available.")
    filter1, filter2, filter3 = st.columns(3)
    state_values = sorted(customers["customer_state"].dropna().unique().tolist())
    category_values = sorted(item_geo["product_category_name"].dropna().unique().tolist())
    with filter1:
        selected_states = st.multiselect("Customer state", state_values, default=[])
    with filter2:
        selected_categories = st.multiselect("Product category", category_values, default=[])
    with filter3:
        min_date = delivered["order_purchase_timestamp"].min()
        max_date = delivered["order_purchase_timestamp"].max()
        if pd.notna(min_date) and pd.notna(max_date):
            date_range = st.date_input("Purchase date range", value=(min_date.date(), max_date.date()), min_value=min_date.date(), max_value=max_date.date())
        else:
            date_range = None

    filtered_orders = delivered.copy()
    if selected_states:
        filtered_orders = filtered_orders.merge(
            customers[["customer_id", "customer_state"]].drop_duplicates("customer_id"),
            on="customer_id", how="left"
        )
        filtered_orders = filtered_orders[filtered_orders["customer_state"].isin(selected_states)]
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        filtered_orders = filtered_orders[
            filtered_orders["order_purchase_timestamp"].dt.date.between(start_date, end_date)
        ]
    filtered_ids = filtered_orders["order_id"].unique()
    filtered_items = delivered_items[delivered_items["order_id"].isin(filtered_ids)].copy()
    if selected_categories:
        filtered_items = filtered_items[filtered_items["product_category_name"].isin(selected_categories)] if "product_category_name" in filtered_items else filtered_items.merge(
            products[["product_id", "product_category_name"]], on="product_id", how="left"
        ).query("product_category_name in @selected_categories")

    filtered_customer_ids = filtered_orders["customer_id"].dropna().unique()
    filtered_customer_summary = customer_summary[customer_summary["customer_id"].isin(filtered_customer_ids)]
    filtered_customer_geo = customer_geo[customer_geo["customer_id"].isin(filtered_customer_ids)]
    filtered_reviews = reviews[reviews["order_id"].isin(filtered_ids)]

    total_customers = filtered_customer_summary["customer_id"].nunique()
    repeat_customers = int((filtered_customer_summary["order_count"] > 1).sum())
    repeat_rate = repeat_customers / total_customers if total_customers else 0
    spend_total = filtered_items["item_sales"].sum()
    average_spend = filtered_customer_summary["item_spend"].mean() if not filtered_customer_summary.empty else np.nan

    section_heading("CUSTOMER BASE", "Customer overview", "Metrics recalculate for the selected customer states and purchase dates.")
    # Customer value KPIs
    total_items_sold = len(filtered_items)

    average_item_value = (
        spend_total / total_items_sold
        if total_items_sold > 0 else 0
    )

    customer_metrics = [
        ("TOTAL CUSTOMERS", f"{total_customers:,}", "Customers in the filtered customer base"),
        ("TOTAL ITEM SALES", brl(spend_total, True), "Filtered product sales; freight excluded"),
        ("ITEMS SOLD", f"{total_items_sold:,}", "Total filtered order items"),
        ("AVERAGE ITEM VALUE", brl(average_item_value), "Average sales value per item"),
    ]

    cols = st.columns(4)
    for col, metric in zip(cols, customer_metrics):
        with col:
            metric_card(*metric)

    # Geography maps
    section_heading("CUSTOMER GEOGRAPHY", "Where customers and sellers are located", "Coordinates are averaged by postal-code prefix before joining to customer and seller records.")
    map_left, map_right = st.columns(2, gap="large")
    with map_left:
        st.markdown("**Customer density across Brazil**")
        if not filtered_customer_geo.empty:
            st.pydeck_chart(pdk.Deck(
                layers=[map_layer(filtered_customer_geo, "[45, 214, 232, 150]", radius=2300)],
                initial_view_state=map_view(filtered_customer_geo),
                map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
                tooltip={"text": "Customer location"},
            ), use_container_width=True)
        else:
            st.info("No customer coordinates are available for the selected filters.")
        st.caption(f"{len(filtered_customer_geo):,} customer records with matched coordinates.")
    with map_right:
        st.markdown("**Seller distribution across Brazil**")
        if not selected_states:
            visible_sellers = seller_geo
        else:
            visible_sellers = seller_geo[seller_geo["seller_state"].isin(selected_states)]
        if not visible_sellers.empty:
            st.pydeck_chart(pdk.Deck(
                layers=[map_layer(visible_sellers, "[167, 139, 250, 170]", radius=2600)],
                initial_view_state=map_view(visible_sellers),
                map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
                tooltip={"text": "Seller location"},
            ), use_container_width=True)
        else:
            st.info("No seller coordinates are available for the selected filters.")
        st.caption(f"{len(visible_sellers):,} seller records with matched coordinates.")

    map_left2, map_right2 = st.columns(2, gap="large")
    with map_left2:
        st.markdown("**Customer location intensity**")
        if not filtered_customer_geo.empty:
            heat = pdk.Layer(
                "HeatmapLayer", data=filtered_customer_geo, get_position="[lng, lat]",
                get_weight=1, radius_pixels=45, intensity=1, threshold=0.05,
            )
            st.pydeck_chart(pdk.Deck(
                layers=[heat],
                initial_view_state=map_view(filtered_customer_geo),
                map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
            ), use_container_width=True)
        else:
            st.info("No location data for this selection.")
    with map_right2:
        st.markdown("**Customer-to-seller regional flow**")
        flow_base = item_geo[item_geo["order_id"].isin(filtered_ids)].copy()
        if selected_states:
            flow_base = flow_base[flow_base["customer_state"].isin(selected_states)]
        flow_base = flow_base.dropna(subset=["customer_state", "seller_state"])
        flows = flow_base.groupby(["customer_state", "seller_state"], as_index=False).agg(
            orders=("order_id", "nunique"), sales=("item_sales", "sum")
        ).sort_values("orders", ascending=False).head(18)
        # Approximate state centroids from available customer/seller postal coordinates
        cust_centres = customer_geo.groupby("customer_state")[["lat", "lng"]].mean()
        sell_centres = seller_geo.groupby("seller_state")[["lat", "lng"]].mean()
        arc_rows = []
        for row in flows.itertuples():
            if row.customer_state in cust_centres.index and row.seller_state in sell_centres.index:
                c = cust_centres.loc[row.customer_state]
                s = sell_centres.loc[row.seller_state]
                arc_rows.append({
                    "from_lng": float(c["lng"]), "from_lat": float(c["lat"]),
                    "to_lng": float(s["lng"]), "to_lat": float(s["lat"]),
                    "orders": int(row.orders), "route": f"{row.customer_state} → {row.seller_state}",
                })
        if arc_rows:
            arc_df = pd.DataFrame(arc_rows)
            arc_layer = pdk.Layer(
                "ArcLayer", data=arc_df, get_source_position="[from_lng, from_lat]",
                get_target_position="[to_lng, to_lat]", get_source_color="[69,214,232,180]",
                get_target_color="[99,140,255,190]", get_width="2 + orders / 80",
                pickable=True, auto_highlight=True,
            )
            st.pydeck_chart(pdk.Deck(
                layers=[arc_layer],
                initial_view_state=map_view(arc_df, "from_lat", "from_lng"),
                map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
                tooltip={"text": "{route}\nOrders: {orders}"},
            ), use_container_width=True)
            st.caption("Top 18 state-to-state customer/seller flows by distinct delivered orders; lines connect state coordinate averages.")
        else:
            st.info("Not enough matched state coordinates to draw regional flows.")

    # State sales view
    section_heading("REGIONAL PERFORMANCE", "Item sales by customer state", "A state-level comparison using customer state; item sales exclude freight.")

    state_order_lookup = filtered_orders[["order_id", "customer_id"]].merge(
        customers[["customer_id", "customer_state"]].drop_duplicates("customer_id"),
        on="customer_id",
        how="left"
    ).drop_duplicates("order_id")

    state_sales_data = filtered_items.merge(
        state_order_lookup[["order_id", "customer_state"]],
        on="order_id",
        how="left"
    )

    state_sales = (
        state_sales_data
        .groupby("customer_state", as_index=False)
        .agg(
            item_sales=("item_sales", "sum"),
            orders=("order_id", "nunique")
        )
        .sort_values("item_sales", ascending=False)
    )

    if not state_sales.empty:
        fig = px.bar(
            state_sales,
            x="customer_state",
            y="item_sales",
            color="item_sales",
            color_continuous_scale=["#25416c", "#638cff", "#45d6e8"],
            hover_data={"orders": True, "item_sales": ":,.0f"},
            title="Item sales by Brazilian state"
        )
        st.plotly_chart(dark_chart(fig, 330), use_container_width=True)
    else:
        st.info("No state-level sales data is available for the selected filters.")

    # RFM segmentation based on existing project segment counts
    section_heading("CUSTOMER SEGMENTATION", "RFM customer segments", "Project-defined segment counts supplied in the existing analysis; these are not recalculated by the cleaning module.")
    rfm = pd.DataFrame({
        "Segment": ["Other Customers", "Hibernating", "New Customers", "At Risk", "Loyal Customers", "Champions"],
        "Customers": [52700, 20951, 16906, 1617, 1130, 54],
    })
    rfm_cols = st.columns([1.05, 1.4], gap="large")
    with rfm_cols[0]:
        fig = px.pie(rfm, names="Segment", values="Customers", hole=.68,
                     color_discrete_sequence=["#638cff", "#7c83fd", "#45d6e8", "#f59e72", "#39d6a0", "#c084fc"],
                     title="Customer segment mix")
        fig.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(dark_chart(fig, 340), use_container_width=True)
    with rfm_cols[1]:
        fig = px.bar(rfm.sort_values("Customers"), x="Customers", y="Segment", orientation="h",
                     color="Customers", color_continuous_scale=["#25416c", "#638cff", "#45d6e8"],
                     title="Customers by RFM segment")
        st.plotly_chart(dark_chart(fig, 340), use_container_width=True)
    st.markdown('<div class="insight">The RFM segment figures are the previously calculated project results. The cleaning script shared for this dashboard does not contain the RFM calculation, so these counts are displayed as project-level reference values rather than being filtered.</div>', unsafe_allow_html=True)

    # Retention and customer value
    section_heading("RETENTION & CUSTOMER VALUE", "Repeat purchasing behaviour", "Calculated from delivered orders in the current filter selection.")
    repeat_rows = filtered_customer_summary[filtered_customer_summary["order_count"] > 1]
    one_time_rows = filtered_customer_summary[filtered_customer_summary["order_count"] == 1]
    avg_one = one_time_rows["item_spend"].mean() if not one_time_rows.empty else np.nan
    avg_repeat = repeat_rows["item_spend"].mean() if not repeat_rows.empty else np.nan
    v1, v2 = st.columns(2, gap="large")
    with v1:
        value_df = pd.DataFrame({
            "Customer type": ["One-time", "Repeat"],
            "Average item spend": [avg_one, avg_repeat],
            "Customers": [len(one_time_rows), len(repeat_rows)],
        })
        fig = px.bar(value_df, x="Customer type", y="Average item spend", color="Customer type",
                     color_discrete_sequence=["#638cff", "#45d6e8"], title="Average historical item spend")
        st.plotly_chart(dark_chart(fig, 320), use_container_width=True)
    with v2:
        counts_df = pd.DataFrame({"Customer type": ["One-time", "Repeat"], "Customers": [len(one_time_rows), len(repeat_rows)]})
        fig = px.pie(counts_df, names="Customer type", values="Customers", hole=.68,
                     color_discrete_sequence=["#638cff", "#45d6e8"], title="One-time vs repeat customers")
        st.plotly_chart(dark_chart(fig, 320), use_container_width=True)

    # Second purchase interval, calculated at customer level
    if not repeat_rows.empty:
        order_dates = filtered_orders[["customer_id", "order_purchase_timestamp"]].dropna().sort_values("order_purchase_timestamp")
        second_dates = order_dates.groupby("customer_id").nth(1).reset_index()
        first_dates = order_dates.groupby("customer_id").first().reset_index()
        intervals = first_dates.merge(second_dates, on="customer_id", suffixes=("_first", "_second"))
        if not intervals.empty:
            intervals["days_to_second"] = (
                intervals["order_purchase_timestamp_second"] - intervals["order_purchase_timestamp_first"]
            ).dt.total_seconds() / 86400
            intervals = intervals[intervals["days_to_second"].ge(0)]
            if not intervals.empty:
                fig = px.histogram(intervals, x="days_to_second", nbins=35,
                                   color_discrete_sequence=["#a78bfa"], title="Time between first and second purchase")
                fig.update_layout(xaxis_title="Days to second purchase", yaxis_title="Repeat customers")
                st.plotly_chart(dark_chart(fig, 300), use_container_width=True)

    # Product category and monthly trends
    section_heading("PRODUCT & SALES SIGNALS", "Category demand and monthly trends", "Sales and order counts are based on filtered delivered orders.")
    cat_col, trend_col = st.columns(2, gap="large")
    with cat_col:
        cat = filtered_items.copy()

        if "product_category_name" not in cat.columns:
            cat = cat.merge(
                products[["product_id", "product_category_name"]],
                on="product_id",
                how="left"
            )

        cat = (
            cat.groupby("product_category_name", as_index=False)
            .agg(item_sales=("item_sales", "sum"))
            .nlargest(12, "item_sales")
        )
        if not cat.empty:
            fig = px.bar(cat.sort_values("item_sales"), x="item_sales", y="product_category_name", orientation="h",
                         color="item_sales", color_continuous_scale=["#25416c", "#638cff", "#45d6e8"],
                         title="Top product categories by item sales")
            st.plotly_chart(dark_chart(fig, 380), use_container_width=True)
    with trend_col:
        trend = filtered_items.groupby("purchase_month", as_index=False).agg(
            item_sales=("item_sales", "sum"), orders=("order_id", "nunique")
        ).dropna(subset=["purchase_month"])
        if not trend.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=trend["purchase_month"], y=trend["item_sales"], mode="lines+markers",
                                     name="Item sales", line=dict(color="#45d6e8", width=3), fill="tozeroy",
                                     fillcolor="rgba(69,214,232,.08)"))
            fig.add_trace(go.Bar(x=trend["purchase_month"], y=trend["orders"], name="Orders",
                                 marker_color="rgba(99,140,255,.42)", yaxis="y2"))
            fig.update_layout(title="Monthly item sales and orders",
                              yaxis=dict(title="Item sales (R$)"),
                              yaxis2=dict(title="Orders", overlaying="y", side="right", showgrid=False),
                              legend=dict(orientation="h", y=1.12))
            st.plotly_chart(dark_chart(fig, 380), use_container_width=True)

    # Delivery and review analysis
    section_heading("DELIVERY & CUSTOMER EXPERIENCE", "Delivery performance and review scores", "Review comparisons are descriptive associations, not proof of causation.")
    review_delivery = reviews.merge(filtered_orders[["order_id", "is_late", "delivery_days"]], on="order_id", how="inner")
    delivery_cols = st.columns(2, gap="large")
    with delivery_cols[0]:
        if not review_delivery.empty:
            state_delivery_data = filtered_orders.drop(
                columns=["customer_state"], errors="ignore"
            ).merge(
                customers[["customer_id", "customer_state"]].drop_duplicates("customer_id"),
                on="customer_id",
                how="left"
            )

            state_delivery = (
                state_delivery_data
                .groupby("customer_state", as_index=False)
                .agg(
                    late_rate=("is_late", "mean"),
                    orders=("order_id", "nunique")
                )
                .sort_values("late_rate", ascending=False)
            )
            fig = px.bar(state_delivery, x="customer_state", y="late_rate", color="late_rate",
                         color_continuous_scale=["#39d6a0", "#f5b75e", "#ef6b83"],
                         title="Late-delivery share by customer state")
            fig.update_yaxes(tickformat=".0%")
            st.plotly_chart(dark_chart(fig, 330), use_container_width=True)
    with delivery_cols[1]:
        if not review_delivery.empty:
            review_delivery["delivery_group"] = np.where(review_delivery["is_late"].eq(True), "Late", "On time")
            fig = px.box(review_delivery, x="delivery_group", y="review_score",
                         color="delivery_group", color_discrete_sequence=["#45d6e8", "#ef8b79"],
                         title="Delivery timing vs review score")
            st.plotly_chart(dark_chart(fig, 330), use_container_width=True)

    review_left, review_right = st.columns(2, gap="large")
    with review_left:
        if not review_delivery.empty:
            rating = review_delivery["review_score"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0).rename_axis("Rating").reset_index(name="Reviews")
            fig = px.bar(rating, x="Rating", y="Reviews", color="Rating",
                         color_continuous_scale=["#ef6b83", "#f5b75e", "#45d6e8"],
                         title="Review rating distribution")
            st.plotly_chart(dark_chart(fig, 310), use_container_width=True)
    with review_right:
        if not review_delivery.empty:
            scatter = review_delivery.dropna(subset=["delivery_days", "review_score"])
            if len(scatter) > 4000:
                scatter = scatter.sample(4000, random_state=42)
            fig = px.scatter(scatter, x="delivery_days", y="review_score", color="is_late",
                             color_discrete_map={True: "#ef8b79", False: "#45d6e8"},
                             opacity=.55, title="Delivery time vs review score")
            fig.update_layout(xaxis_title="Delivery time (days)", yaxis_title="Review score")
            st.plotly_chart(dark_chart(fig, 310), use_container_width=True)

    # Customer value bubble chart
    section_heading("CUSTOMER VALUE", "Customer spending distribution", "Each point represents one customer; historical item spend is not a forecast of future value.")
    bubble = filtered_customer_summary.dropna(subset=["item_spend", "order_count"]).copy()
    if not bubble.empty:
        if len(bubble) > 5000:
            bubble = bubble.sample(5000, random_state=42)
        fig = px.scatter(bubble, x="order_count", y="item_spend", size="item_count",
                         color="customer_type", color_discrete_map={"One-time": "#638cff", "Repeat": "#45d6e8"},
                         hover_data={"customer_id": True, "order_count": True, "item_spend": ":,.2f"},
                         title="Customer order frequency vs item spend")
        st.plotly_chart(dark_chart(fig, 360), use_container_width=True)

    # Key evidence-based observations
    section_heading("KEY INSIGHTS", "What the filtered data suggests", "Use these observations as starting points for further investigation.")
    insight_cols = st.columns(3)
    with insight_cols[0]:
        panel("Repeat purchasing", f"{repeat_rate:.2%} of customers in this selection placed more than one delivered order. This is an observed historical rate.")
    with insight_cols[1]:
        panel("Customer value", f"Average item spend is {brl(avg_repeat)} for repeat customers and {brl(avg_one)} for one-time customers in this selection.")
    with insight_cols[2]:
        late_share = filtered_orders["is_late"].fillna(False).mean() if not filtered_orders.empty else np.nan
        panel("Delivery performance", f"{late_share:.1%} of filtered delivered orders are marked late." if pd.notna(late_share) else "No delivered orders in the current selection.")

# ---------- AI Recommendations ----------
elif page == "AI Recommendations":
    hero(
        "Turn evidence into action.",
        "AI-assisted business analysis grounded in validated project metrics. The model explains evidence; it does not create the underlying numbers.",
        "● AI RECOMMENDATIONS  ·  GROQ POWERED",
    )
    section_heading("VALIDATED EVIDENCE", "Delivery and customer satisfaction", "The figures below are calculated from the loaded Olist datasets.")
    review_join = reviews.merge(delivered[["order_id", "is_late"]], on="order_id", how="inner")
    on_time_reviews = review_join.loc[review_join["is_late"].eq(False), "review_score"].mean()
    late_reviews = review_join.loc[review_join["is_late"].eq(True), "review_score"].mean()
    cols = st.columns(3)
    with cols[0]:
        metric_card("ON-TIME REVIEWS", f"{on_time_reviews:.2f} / 5" if pd.notna(on_time_reviews) else "—", "Average review score")
    with cols[1]:
        metric_card("LATE-DELIVERY REVIEWS", f"{late_reviews:.2f} / 5" if pd.notna(late_reviews) else "—", "Average review score")
    with cols[2]:
        diff = on_time_reviews - late_reviews if pd.notna(on_time_reviews) and pd.notna(late_reviews) else np.nan
        metric_card("SCORE DIFFERENCE", f"{diff:.2f}" if pd.notna(diff) else "—", "Points between group averages")
    st.markdown('<div class="insight">Late-delivery reviews may highlight a customer-experience risk. This association does not establish that delivery timing alone caused the lower scores.</div>', unsafe_allow_html=True)

    section_heading("AI BUSINESS ANALYSIS", "Generate an evidence-based explanation", "Uses your existing Python recommendation and Groq integration.")
    if st.button("Generate AI recommendation", type="primary"):
        with st.spinner("Analysing validated evidence..."):
            try:
                from src.ai.analyze import generate_ai_analysis
                result = generate_ai_analysis()
                st.success("Analysis generated.")
                st.markdown(result["analysis"] if isinstance(result, dict) else str(result))
            except Exception as exc:
                st.error("The AI analysis could not be generated. Your validated metrics remain available.")
                st.caption(f"Technical detail: {exc}")
    else:
        st.info("Select the button to generate the AI explanation. Your GROQ_API_KEY must be configured locally in .env.")
    section_heading("HOW TO INTERPRET", "Keep recommendations testable", "Treat AI-generated actions as hypotheses, then measure outcomes.")
    panel("Suggested business direction", "Investigate where delivery delays occur, review fulfilment and carrier processes, and test improvements in delivery communication. Compare delivery performance and review scores before and after the test. Additional operational data is needed to identify root causes.")

# ---------- AI Business Assistant ----------
elif page == "AI Business Assistant":
    hero(
        "Ask your business anything.",
        "Explore Olist performance through a conversational AI assistant. Ask questions about sales, customers, delivery, reviews and business performance.",
        "● INTERACTIVE AI ASSISTANT  ·  GROQ POWERED",
    )
    section_heading("YOUR BUSINESS COPILOT", "What would you like to understand?", "Ask a question about the marketplace or choose a suggested prompt.")
    if "olist_chat_history" not in st.session_state:
        st.session_state.olist_chat_history = []

    # Evidence is calculated from the currently loaded data, rather than hard-coded.
    on_time_count = int((~delivered["is_late"].fillna(False)).sum())
    late_count = int(delivered["is_late"].fillna(False).sum())
    review_join = reviews.merge(delivered[["order_id", "is_late"]], on="order_id", how="inner")
    on_time_score = review_join.loc[review_join["is_late"].eq(False), "review_score"].mean()
    late_score = review_join.loc[review_join["is_late"].eq(True), "review_score"].mean()
    category_sales = delivered_items.merge(products[["product_id", "product_category_name"]], on="product_id", how="left").groupby("product_category_name")["item_sales"].sum().nlargest(5)
    monthly_sales = delivered_items.groupby("purchase_month")["item_sales"].sum()
    peak_month = monthly_sales.idxmax() if not monthly_sales.empty else None

    business_context = f"""
VALIDATED OLIST PROJECT EVIDENCE
Dataset: Brazilian Olist marketplace, observed period 2016–2018.
- Delivered orders: {delivered['order_id'].nunique():,}.
- Delivered item count: {len(delivered_items):,}.
- Item sales: {brl(delivered_items['item_sales'].sum())}; excludes freight and is NOT profit or accounting net revenue.
- Freight value: {brl(delivered_items['freight_value'].sum())}; tracked separately.
- Customers with at least one delivered order: {customer_summary['customer_id'].nunique():,}.
- Repeat customers: {int((customer_summary['order_count'] > 1).sum()):,}.
- Repeat customer rate: {(customer_summary['order_count'] > 1).mean():.2%}.
- Average delivery time: {delivered['delivery_days'].mean():.2f} days.
- On-time delivered orders: {on_time_count:,}; late delivered orders: {late_count:,}.
- Average review score for on-time orders: {on_time_score:.2f}/5.
- Average review score for late orders: {late_score:.2f}/5.
- Top item-sales categories: {', '.join([f'{name} ({brl(value)})' for name, value in category_sales.items()])}.
- Peak item-sales month: {peak_month:%B %Y if peak_month is not None else 'not available'}.
Caveats:
- Item sales are item price totals, excluding freight; they are not profit or accounting net revenue.
- Delivery/review comparisons are associations, not proof of causation.
- RFM segments are project-defined descriptive rules, not predictions.
- Do not invent causes, metrics, periods, targets or data fields not listed here.
"""
    suggestions = [
        "Why are repeat purchases low?",
        "What should we investigate to improve delivery satisfaction?",
        "Which product categories have the highest item sales?",
        "What are the main business opportunities in this dataset?",
    ]
    st.markdown("**Try asking:**")
    suggestion_cols = st.columns(2)
    for index, suggestion in enumerate(suggestions):
        with suggestion_cols[index % 2]:
            if st.button(suggestion, key=f"olist_suggestion_{index}", use_container_width=True):
                st.session_state.olist_pending_question = suggestion

    st.markdown("---")
    left, right = st.columns([4, 1])
    with left:
        st.markdown("**Conversation**")
        st.caption("The assistant uses metrics calculated from the loaded project datasets.")
    with right:
        if st.button("Clear chat", key="clear_olist_chat", use_container_width=True):
            st.session_state.olist_chat_history = []
            st.session_state.pop("olist_pending_question", None)
            st.rerun()

    for message in st.session_state.olist_chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    pending_question = st.session_state.pop("olist_pending_question", None)
    user_question = st.chat_input("Ask about sales, customers, delivery problems or business opportunities...")
    question = user_question or pending_question

    if question:
        st.session_state.olist_chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        history_text = "\n".join(
            f"{'USER' if item['role'] == 'user' else 'ASSISTANT'}: {item['content']}"
            for item in st.session_state.olist_chat_history[-5:-1]
        )
        prompt = f"""
You are Olist AI Business Assistant, a practical e-commerce business analyst.
Use ONLY the validated project evidence below for project-specific facts.
Answer directly in plain language. When useful, explain: what the data shows, what it may mean,
what to investigate or test next, and how to measure the result.
Never invent figures, causes, time periods, targets or fields. Do not call item sales profit.
Distinguish observations from possible explanations and proposed actions. Association is not causation.
If evidence is insufficient, say what additional data is needed. Keep the answer concise and professional.

PROJECT EVIDENCE:
{business_context}

RECENT CONVERSATION:
{history_text if history_text else "No previous messages."}

CURRENT USER QUESTION:
{question}
"""
        with st.chat_message("assistant"):
            with st.spinner("Reviewing your business data..."):
                try:
                    from src.ai.gemini_client import ask_gemini
                    answer = ask_gemini(prompt)
                    if not answer:
                        answer = "I couldn't generate a response this time. Please try asking in a different way."
                    st.markdown(answer)
                    st.session_state.olist_chat_history.append({"role": "assistant", "content": answer})
                except Exception as exc:
                    st.error("I couldn't connect to the AI service. Check that GROQ_API_KEY is configured in your local .env file.")
                    st.caption(f"Technical detail: {exc}")
                    st.caption("Your dashboard data remains available even if the AI service is unavailable.")

st.markdown('<div class="footer">OLIST INTELLIGENCE · DATA-DRIVEN DECISIONS · PYTHON / PLOTLY / PYDECK / STREAMLIT</div>', unsafe_allow_html=True)
