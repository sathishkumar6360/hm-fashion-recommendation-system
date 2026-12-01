
import streamlit as st
from Src.recommender import FashionRecommender

st.set_page_config(
    page_title="Fashion Recommender",
    page_icon="👕",
    layout="wide"
)

@st.cache_resource
def load_recommender():
    recommender = FashionRecommender()
    recommender.load_data()
    recommender.train()
    return recommender

st.title("H&M Fashion Recommendation System")
st.write("Discover fashion items recommended for you.")

recommender = load_recommender()

customers = sorted(
    recommender.transactions["customer_id"].unique()
)

selected_customer = st.selectbox(
    "Select Customer ID",
    customers
)

top_n = st.slider(
    "Number of recommendations",
    1, 10, 5
)

if st.button("Get Recommendations"):
    recommendations = recommender.recommend(
        selected_customer,
        top_n
    )

    st.subheader("Recommended Fashion Items")
    st.dataframe(
        recommendations,
        use_container_width=True,
        hide_index=True
    )
