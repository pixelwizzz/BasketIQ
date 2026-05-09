# pyrefly: ignore [missing-import]
import streamlit as st
import requests
import pandas as pd
# pyrefly: ignore [missing-import]
import plotly.express as px
import plotly.graph_objects as go

# ──────────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="BasketIQ — AI Grocery Recommender",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://127.0.0.1:8000/recommend"

AVAILABLE_ITEMS = sorted([
    "onions", "tomatoes", "coriander leaves", "milk", "sugar",
    "ghee", "basmati rice", "wheat flour", "curd", "green chillies",
    "mustard seeds", "cardamom", "mustard oil", "garlic", "paneer",
    "coconut", "curry leaves", "coffee powder", "tea powder",
    "potatoes", "ginger", "turmeric", "salt", "cumin seeds",
    "red chilli powder", "banana", "lemon", "oats", "rajma",
    "capsicum", "methi leaves", "tamarind",
])

ITEM_EMOJI = {
    "onions": "🧅", "tomatoes": "🍅", "milk": "🥛", "sugar": "🍬",
    "ghee": "🧈", "basmati rice": "🍚", "wheat flour": "🌾", "curd": "🥣",
    "green chillies": "🌶️", "garlic": "🧄", "paneer": "🧀", "coconut": "🥥",
    "coffee powder": "☕", "tea powder": "🍵", "potatoes": "🥔", "ginger": "🫚",
    "banana": "🍌", "lemon": "🍋", "oats": "🥣", "capsicum": "🫑",
    "cardamom": "🌿", "mustard seeds": "🟡", "mustard oil": "🫒",
    "curry leaves": "🍃", "coriander leaves": "🌿", "turmeric": "🟠",
    "salt": "🧂", "cumin seeds": "🟤", "red chilli powder": "🔴",
    "rajma": "🫘", "methi leaves": "🥬", "tamarind": "🟫",
}


def get_emoji(item):
    return ITEM_EMOJI.get(item.lower(), "🛒")


# ──────────────────────────────────────────────
# CUSTOM THEME CSS
# ──────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global */
    .stApp {
        font-family: 'Inter', sans-serif;
    }

    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Hero Section */
    .hero-container {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }

    .hero-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(99, 102, 241, 0.08) 0%, transparent 70%);
        animation: pulse 8s ease-in-out infinite;
    }

    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 1; }
    }

    .hero-title {
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #a78bfa, #818cf8, #60a5fa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        position: relative;
        letter-spacing: -0.02em;
    }

    .hero-subtitle {
        color: #94a3b8;
        font-size: 1.05rem;
        font-weight: 400;
        position: relative;
        line-height: 1.6;
    }

    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
        border: 1px solid rgba(129, 140, 248, 0.15);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
    }

    .metric-card:hover {
        border-color: rgba(129, 140, 248, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.15);
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #a78bfa, #60a5fa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .metric-label {
        color: #94a3b8;
        font-size: 0.85rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-top: 0.3rem;
    }

    /* Cart Item Tags */
    .cart-tag {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: linear-gradient(135deg, #312e81, #3730a7);
        border: 1px solid rgba(129, 140, 248, 0.25);
        color: #c7d2fe;
        padding: 8px 16px;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 500;
        margin: 4px;
        transition: all 0.2s ease;
    }

    .cart-tag:hover {
        background: linear-gradient(135deg, #3730a7, #4338ca);
        border-color: rgba(129, 140, 248, 0.5);
        transform: scale(1.03);
    }

    /* Suggestion Card */
    .suggestion-card {
        background: linear-gradient(135deg, #064e3b 0%, #065f46 100%);
        border: 1px solid rgba(52, 211, 153, 0.2);
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 12px;
        transition: all 0.25s ease;
    }

    .suggestion-card:hover {
        border-color: rgba(52, 211, 153, 0.5);
        transform: translateX(4px);
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.15);
    }

    .suggestion-emoji {
        font-size: 2rem;
        flex-shrink: 0;
    }

    .suggestion-name {
        color: #a7f3d0;
        font-size: 1.1rem;
        font-weight: 600;
    }

    .suggestion-reason {
        color: #6ee7b7;
        font-size: 0.82rem;
        font-weight: 400;
        opacity: 0.8;
    }

    /* Section Headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        color: #e2e8f0;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .section-badge {
        background: linear-gradient(135deg, #4338ca, #6366f1);
        color: white;
        font-size: 0.7rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 3rem 2rem;
        color: #64748b;
    }

    .empty-state-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        opacity: 0.5;
    }

    .empty-state-text {
        font-size: 1rem;
        line-height: 1.7;
    }

    /* Footer */
    .custom-footer {
        text-align: center;
        color: #475569;
        font-size: 0.8rem;
        padding: 2rem 0 1rem;
        border-top: 1px solid rgba(100, 116, 139, 0.15);
        margin-top: 3rem;
    }

    .custom-footer a {
        color: #818cf8;
        text-decoration: none;
    }

    /* Info card in sidebar */
    .info-card {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
        border: 1px solid rgba(129, 140, 248, 0.15);
        border-radius: 12px;
        padding: 1.2rem;
        margin-bottom: 1rem;
    }

    .info-card-title {
        color: #a78bfa;
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }

    .info-card-text {
        color: #94a3b8;
        font-size: 0.82rem;
        line-height: 1.6;
    }

    /* Plotly chart background fix */
    .stPlotlyChart {
        border-radius: 14px;
        overflow: hidden;
    }

    /* Multiselect tweaks */
    div[data-baseweb="select"] {
        border-radius: 12px !important;
    }

    /* Stacked animation for cards */
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .suggestion-card {
        animation: slideIn 0.4s ease-out forwards;
    }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
# SESSION STATE
# ──────────────────────────────────────────────
if "cart_items" not in st.session_state:
    st.session_state.cart_items = []

if "recommendation_history" not in st.session_state:
    st.session_state.recommendation_history = []


def add_to_cart(item):
    if item not in st.session_state.cart_items:
        st.session_state.cart_items = st.session_state.cart_items + [item]


# ──────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0;">
        <span style="font-size: 3rem;">🧠</span>
        <h2 style="
            background: linear-gradient(135deg, #a78bfa, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0.5rem 0 0;
            font-weight: 800;
        ">BasketIQ</h2>
        <p style="color: #64748b; font-size: 0.85rem;">AI-Powered Grocery Intelligence</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">🔬 How It Works</div>
        <div class="info-card-text">
            Uses the <strong>Apriori algorithm</strong> to discover hidden patterns in 3,000+ Indian grocery transactions.
            When you add items, the engine finds rules like:<br>
            <code>onions + tomatoes → garlic</code>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">📊 Model Stats</div>
        <div class="info-card-text">
            • <strong>3,000</strong> transaction records<br>
            • <strong>Train/Test</strong> split: 80/20<br>
            • <strong>Min Support</strong>: 0.015<br>
            • <strong>Min Lift</strong>: 1.2
        </div>
    </div>
    """, unsafe_allow_html=True)

    top_n = st.slider("🎯 Max Suggestions", min_value=1, max_value=10, value=5, help="Number of recommendations to show")

    st.markdown("---")

    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">🛠️ Tech Stack</div>
        <div class="info-card-text">
            Python · FastAPI · Streamlit<br>
            mlxtend · Pandas · Plotly
        </div>
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────
# HERO SECTION
# ──────────────────────────────────────────────
st.markdown("""
<div class="hero-container">
    <div class="hero-title">AI-Powered Grocery Recommender</div>
    <div class="hero-subtitle">
        Add items to your basket and let our Apriori engine surface hidden shopping patterns
        from 3,000+ Indian grocery transactions — so you never forget an ingredient again.
    </div>
</div>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
# METRICS ROW
# ──────────────────────────────────────────────
try:
    rules_df = pd.read_csv("outputs/train_rules.csv")
    total_rules = len(rules_df)
    avg_confidence = rules_df["confidence"].mean()
    avg_lift = rules_df["lift"].mean()
except Exception:
    total_rules = "—"
    avg_confidence = 0
    avg_lift = 0

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{total_rules}</div>
        <div class="metric-label">Association Rules</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">3,000</div>
        <div class="metric-label">Transactions Analyzed</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_confidence:.0%}</div>
        <div class="metric-label">Avg Confidence</div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_lift:.1f}x</div>
        <div class="metric-label">Avg Lift Score</div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)


# ──────────────────────────────────────────────
# MAIN CONTENT
# ──────────────────────────────────────────────
col_cart, col_spacer, col_suggest = st.columns([5, 0.5, 5])

with col_cart:
    st.markdown("""
    <div class="section-header">
        🛒 Your Basket
        <span class="section-badge">Interactive</span>
    </div>
    """, unsafe_allow_html=True)

    st.multiselect(
        "Search and add grocery items:",
        options=AVAILABLE_ITEMS,
        key="cart_items",
        placeholder="Type to search — e.g., onions, tomatoes...",
        label_visibility="collapsed",
    )

    if st.session_state.cart_items:
        tags_html = "".join(
            f'<span class="cart-tag">{get_emoji(item)} {item.title()}</span>'
            for item in st.session_state.cart_items
        )
        st.markdown(f'<div style="margin-top: 0.5rem;">{tags_html}</div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div style="color: #64748b; font-size: 0.82rem; margin-top: 1rem;">
            {len(st.session_state.cart_items)} item{'s' if len(st.session_state.cart_items) != 1 else ''} in your basket
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">🧺</div>
            <div class="empty-state-text">
                Your basket is empty.<br>
                Start adding items above to get AI-powered suggestions!
            </div>
        </div>
        """, unsafe_allow_html=True)


with col_suggest:
    st.markdown("""
    <div class="section-header">
        💡 AI Suggestions
        <span class="section-badge">Apriori Engine</span>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.cart_items:
        with st.spinner("Analyzing shopping patterns..."):
            try:
                payload = {"items": st.session_state.cart_items, "top_n": top_n}
                response = requests.post(API_URL, json=payload, timeout=5)

                if response.status_code == 200:
                    data = response.json()
                    recommendations = data.get("recommendations", [])

                    if recommendations:
                        for i, rec in enumerate(recommendations):
                            delay = f"animation-delay: {i * 0.08}s;"
                            st.markdown(f"""
                            <div class="suggestion-card" style="opacity:0; {delay}">
                                <div class="suggestion-emoji">{get_emoji(rec)}</div>
                                <div>
                                    <div class="suggestion-name">{rec.title()}</div>
                                    <div class="suggestion-reason">Frequently bought with your items</div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)

                        # Add-to-cart buttons
                        st.markdown("<br>", unsafe_allow_html=True)
                        btn_cols = st.columns(min(len(recommendations), 3))
                        for i, rec in enumerate(recommendations):
                            with btn_cols[i % 3]:
                                st.button(
                                    f"➕ {rec.title()}",
                                    key=f"btn_{rec}",
                                    use_container_width=True,
                                    on_click=add_to_cart,
                                    args=(rec,),
                                )

                        # Track history
                        st.session_state.recommendation_history.append({
                            "cart_size": len(st.session_state.cart_items),
                            "suggestions": len(recommendations),
                        })
                    else:
                        st.markdown("""
                        <div class="empty-state" style="padding: 2rem;">
                            <div class="empty-state-icon">🔍</div>
                            <div class="empty-state-text">
                                No strong patterns found for this combination.<br>
                                Try adding more items to unlock associations!
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error(f"Backend returned status {response.status_code}")

            except requests.exceptions.ConnectionError:
                st.error("🚨 Cannot connect to the API server!")
                st.info("Make sure FastAPI is running: `uvicorn app:app --reload`")
            except requests.exceptions.Timeout:
                st.warning("⏳ Request timed out. The server might be busy.")
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">✨</div>
            <div class="empty-state-text">
                AI-powered recommendations will appear here<br>
                once you add items to your basket.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ──────────────────────────────────────────────
# ANALYTICS SECTION
# ──────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div class="section-header">
    📊 Model Analytics
    <span class="section-badge">Insights</span>
</div>
""", unsafe_allow_html=True)

try:
    rules_df = pd.read_csv("outputs/train_rules.csv")

    tab1, tab2, tab3 = st.tabs(["🔥 Top Rules", "📈 Confidence vs Lift", "🎯 Support Distribution"])

    with tab1:
        top_rules = rules_df.head(15).copy()
        top_rules["rule"] = top_rules["antecedents"] + " → " + top_rules["consequents"]
        top_rules["confidence_pct"] = top_rules["confidence"] * 100

        fig = go.Figure(go.Bar(
            x=top_rules["confidence_pct"],
            y=top_rules["rule"],
            orientation="h",
            marker=dict(
                color=top_rules["lift"],
                colorscale=[[0, "#312e81"], [0.5, "#6366f1"], [1, "#a78bfa"]],
                colorbar=dict(title="Lift", tickfont=dict(color="#94a3b8")),
                line=dict(width=0),
            ),
            hovertemplate="<b>%{y}</b><br>Confidence: %{x:.1f}%<br>Lift: %{marker.color:.1f}<extra></extra>",
        ))

        fig.update_layout(
            title=dict(text="Top 15 Association Rules by Confidence", font=dict(color="#e2e8f0", size=16)),
            xaxis=dict(title="Confidence (%)", color="#94a3b8", gridcolor="rgba(148,163,184,0.1)"),
            yaxis=dict(color="#94a3b8", autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#94a3b8"),
            height=500,
            margin=dict(l=20, r=20, t=50, b=20),
        )

        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        sample = rules_df.head(200)

        fig2 = px.scatter(
            sample,
            x="confidence",
            y="lift",
            size="support",
            color="lift",
            color_continuous_scale=[[0, "#312e81"], [0.5, "#6366f1"], [1, "#a78bfa"]],
            hover_data=["antecedents", "consequents"],
            labels={"confidence": "Confidence", "lift": "Lift", "support": "Support"},
        )

        fig2.update_layout(
            title=dict(text="Confidence vs Lift (size = Support)", font=dict(color="#e2e8f0", size=16)),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#94a3b8"),
            xaxis=dict(gridcolor="rgba(148,163,184,0.1)"),
            yaxis=dict(gridcolor="rgba(148,163,184,0.1)"),
            height=450,
        )

        st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        fig3 = go.Figure(go.Histogram(
            x=rules_df["support"],
            nbinsx=40,
            marker=dict(
                color="#6366f1",
                line=dict(color="#a78bfa", width=1),
            ),
            hovertemplate="Support: %{x:.4f}<br>Count: %{y}<extra></extra>",
        ))

        fig3.update_layout(
            title=dict(text="Support Distribution Across All Rules", font=dict(color="#e2e8f0", size=16)),
            xaxis=dict(title="Support", color="#94a3b8", gridcolor="rgba(148,163,184,0.1)"),
            yaxis=dict(title="Number of Rules", color="#94a3b8", gridcolor="rgba(148,163,184,0.1)"),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#94a3b8"),
            height=400,
        )

        st.plotly_chart(fig3, use_container_width=True)

except FileNotFoundError:
    st.info("Run `python main.py` first to generate association rules for analytics.")
except Exception as e:
    st.warning(f"Could not load analytics: {e}")


# ──────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────
st.markdown("""
<div class="custom-footer">
    Built with ❤️ using <strong>Python</strong> · <strong>FastAPI</strong> · <strong>Streamlit</strong> · <strong>mlxtend</strong><br>
    BasketIQ Recommendations with Apriori Algorithm — Trained on 3,000 Indian Grocery Transactions
</div>
""", unsafe_allow_html=True)