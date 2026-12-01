
import streamlit as st
import html
from Src.recommender import FashionRecommender

st.set_page_config(
    page_title="StyleSense | Fashion Discovery",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #F7F4FF 0%, #FFF1F4 55%, #FFF7ED 100%);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #5427B8, #8C52D9);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #30204F;
    font-family: 'Playfair Display', serif;
}

.hero {
    background: linear-gradient(120deg, #6C3CE9, #B45BEA, #FF7896);
    padding: 42px;
    border-radius: 25px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(108, 60, 233, 0.22);
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 8px;
}

.hero p {
    color: #FFF4FF;
    font-size: 16px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #EEE5FF;
    box-shadow: 0 6px 20px rgba(75, 45, 120, 0.07);
}

.metric-card h2 {
    color: #6C3CE9;
    font-size: 30px;
    margin: 5px 0;
}

.metric-card p {
    color: #827794;
    margin: 0;
}

.product-card {
    background: white;
    border-radius: 20px;
    padding: 20px;
    border: 1px solid #EFE7FF;
    box-shadow: 0 8px 24px rgba(75, 45, 120, 0.08);
    margin-bottom: 16px;
    transition: 0.2s ease;
}

.product-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(108, 60, 233, 0.16);
}

.product-card h3 {
    color: #5427B8;
    font-size: 20px;
}

.product-card p {
    color: #746783;
}

.stButton > button {
    background: linear-gradient(90deg, #6C3CE9, #B45BEA);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 22px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #5427B8, #963FD2);
    color: white;
    border: none;
}

[data-testid="stSelectbox"] > div,
[data-testid="stSlider"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------- Load recommendation engine ----------
@st.cache_resource
def load_recommender():
    engine = FashionRecommender()
    engine.load_data()
    engine.train()
    return engine


try:
    engine = load_recommender()

    # ---------- Sidebar ----------
    with st.sidebar:
        st.markdown("## ✦ StyleSense")
        st.caption("FASHION DISCOVERY STUDIO")
        st.divider()

        st.markdown("### Your preferences")

        customers = sorted(
            engine.transactions["customer_id"].unique()
        )

        customer = st.selectbox(
            "Customer profile",
            customers
        )

        top_n = st.slider(
            "Number of recommendations",
            min_value=3,
            max_value=10,
            value=6
        )

        categories = sorted(
            engine.articles["product_type_name"]
            .dropna()
            .unique()
        )

        category = st.selectbox(
            "Product category",
            ["All categories"] + list(categories)
        )

        st.divider()
        st.caption("DEMO PROJECT · SYNTHETIC DATA")
        st.caption("Recommendations are ranked by purchase popularity.")

    # ---------- Customer information ----------
    customer_transactions = engine.transactions[
        engine.transactions["customer_id"] == customer
    ]

    total_customers = engine.transactions["customer_id"].nunique()
    total_products = engine.articles["article_id"].nunique()
    customer_purchases = len(customer_transactions)

    # ---------- Hero ----------
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">THE PERSONAL STYLE EDIT</div>
        <h1>Discover your next favourite.</h1>
        <p>Explore fashion picks selected from popular products
        and tailored to your purchase history.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f"<p style='color:#77766e;font-size:13px;'>"
        f"YOUR PROFILE &nbsp; / &nbsp; {html.escape(str(customer))}"
        f"</p>",
        unsafe_allow_html=True
    )

    # ---------- Metrics ----------
    m1, m2, m3 = st.columns(3)

    metrics = [
        (m1, "YOUR PURCHASES", customer_purchases),
        (m2, "AVAILABLE PRODUCTS", total_products),
        (m3, "CUSTOMER PROFILES", total_customers)
    ]

    for col, label, value in metrics:
        col.markdown(
            f'<div class="metric-card">'
            f'<div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value:,}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    # ---------- Recommendations ----------
    st.markdown(
        '<div class="section-heading">Curated for you</div>',
        unsafe_allow_html=True
    )
    st.caption("Popular items you have not purchased yet.")

    recommendations = engine.recommend(
        customer,
        top_n=top_n
    )

    if category != "All categories":
        recommendations = recommendations[
            recommendations["product_type_name"] == category
        ]

    if recommendations.empty:
        st.info("No products match this category. Try another category.")
    else:
        st.markdown(
            f"Showing **{len(recommendations)}** recommendations",
        )

        product_columns = st.columns(3)

        for index, (_, product) in enumerate(
            recommendations.iterrows()
        ):
            col = product_columns[index % 3]

            name = html.escape(str(product["prod_name"]))
            product_type = html.escape(
                str(product["product_type_name"])
            )
            colour = html.escape(
                str(product["colour_group_name"])
            )
            article_id = html.escape(str(product["article_id"]))
            count = int(product["purchase_count"])

            with col:
                st.markdown(
                    f"""
                    <div class="product-card">
                        <div class="product-number">
                            STYLE NO. {article_id}
                        </div>
                        <div class="product-name">{name}</div>
                        <div class="product-detail">
                            Category: {product_type}
                        </div>
                        <div class="product-detail">
                            Colour: {colour}
                        </div>
                        <div class="product-tag">
                            {count} demo purchases
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()
    st.caption(
        "StyleSense · Fashion recommendation prototype · "
        "Built with Python, Pandas and Streamlit"
    )

except Exception as error:
    st.error(f"Application error: {error}")
    st.info(
        "Check that the Data and Src folders and their files "
        "are present in your project."
    )


