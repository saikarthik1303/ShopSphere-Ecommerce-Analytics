
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Indian Currency Formatting
def format_inr(value):
    value = f"{value:,.2f}"
    integer, decimal = value.split(".")

    if len(integer) > 3:
        last_three = integer[-3:]
        remaining = integer[:-3]

        groups = []
        while remaining:
            groups.append(remaining[-2:])
            remaining = remaining[:-2]

        integer = ",".join(reversed(groups)) + "," + last_three

    return f"₹{integer}.{decimal}"
# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "data" / "processed"

st.set_page_config(
    page_title="ShopSphere Analytics",
    page_icon="🛒",
    layout="wide"
)

# Professional styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 18px;
        border-radius: 12px;
    }

    h1, h2, h3 {
        font-weight: 650;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. DASHBOARD HEADING
# ==========================================

st.title("🛒 ShopSphere Analytics Dashboard")
st.caption("E-Commerce Business Intelligence Platform")

# ==========================================
# 3. LOAD DATASETS
# ==========================================

@st.cache_data
def load_data(filename):
    return pd.read_csv(DATA_DIR / filename)

category = load_data("category_summary.csv")
city = load_data("city_summary.csv")
monthly = load_data("monthly_sales_summary.csv")
customers = load_data("customer_summary.csv")
customer_features = load_data("customer_features.csv")
orders = load_data("orders_features.csv")
rfm = load_data("customer_rfm_analysis.csv")

# ==========================================
# 4. PREPARE RFM SUMMARY
# ==========================================

segment_summary = (
    rfm.groupby("customer_segment")
    .agg(
        customer_count=("customer_id", "nunique"),
        total_sales=("Monetary", "sum"),
        avg_recency=("recency", "mean"),
        avg_frequency=("frequency", "mean")
    )
    .reset_index()
)

# ==========================================
# 5. CALCULATE BUSINESS KPIs
# ==========================================

total_sales = orders["sales"].sum()
total_profit = orders["profit"].sum()
total_customers = orders["customer_id"].nunique()
total_orders = orders["order_id"].nunique()

average_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100
revenue_per_customer = total_sales / total_customers

# ==========================================
# 6. PROFESSIONAL SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🛒 ShopSphere")
    st.caption("E-Commerce Analytics Platform")

    st.divider()

    st.markdown("### Dashboard Overview")
    st.write(
        "Explore sales, customers and business performance."
    )

    st.divider()

    st.markdown("**Data Information**")

    st.write(f"Total Orders: {total_orders:,}")
    st.write(f"Total Customers: {total_customers:,}")

    st.divider()

    st.caption(
        "Built with Python, Pandas, Streamlit and Plotly"
    )

# ==========================================
# 7. DASHBOARD NAVIGATION
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "Executive Overview",
    "Sales Analysis",
    "Customer Intelligence",
    "RFM Segmentation"
])

# ==========================================
# TAB 1: EXECUTIVE OVERVIEW
# ==========================================

with tab1:

    st.header("Executive Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        f"₹{total_sales / 10000000:.2f} Cr"
    )

    col2.metric(
        "Total Profit",
        f"₹{total_profit / 10000000:.2f} Cr"
    )

    col3.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col4.metric(
        "Total Orders",
        f"{total_orders:,}"
    )
    

    st.divider()

    st.subheader("Additional Business Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Order Value",
        f"₹{average_order_value:,.2f}"
    )

    col2.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )

    col3.metric(
        "Revenue per Customer",
        f"₹{revenue_per_customer:,.2f}"
    )

    st.divider()

    st.subheader("Monthly Sales Trend")

    monthly_chart = px.line(
        monthly,
        x="order_date",
        y="total_sales",
        markers=True,
        title="Sales Performance Over Time"
    )

    monthly_chart.update_layout(
        xaxis_title="Month",
        yaxis_title="Sales (₹)",
        hovermode="x unified"
    )

    st.plotly_chart(
        monthly_chart,
        use_container_width=True
    )

    st.subheader("Category Performance")

    category_chart = px.bar(
        category,
        x="category",
        y="total_sales",
        color="profit_margin_pct",
        hover_data=["total_profit", "quantity_sold"],
        title="Sales by Product Category",
        color_continuous_scale="Blues"
    )

    category_chart.update_layout(
        xaxis_title="Product Category",
        yaxis_title="Sales (₹)"
    )

    st.plotly_chart(
        category_chart,
        use_container_width=True
    )

# ==========================================
# TAB 2: SALES ANALYSIS
# ==========================================

with tab2:

    st.header("Sales Analysis")

    col1, col2 = st.columns(2)

    with col1:

        selected_category = st.selectbox(
            "Select Category",
            ["All"] + sorted(
                category["category"].unique().tolist()
            )
        )

    with col2:

        selected_city = st.selectbox(
            "Select City",
            ["All"] + sorted(
                city["city"].unique().tolist()
            )
        )

    filtered_category = category.copy()
    filtered_city = city.copy()

    if selected_category != "All":

        filtered_category = filtered_category[
            filtered_category["category"] == selected_category
        ]

    if selected_city != "All":

        filtered_city = filtered_city[
            filtered_city["city"] == selected_city
        ]

    st.divider()

    st.subheader("Category Performance")

    category_chart = px.bar(
        filtered_category,
        x="category",
        y="total_sales",
        color="profit_margin_pct",
        hover_data=["total_profit", "quantity_sold"],
        title="Sales by Category",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(
        category_chart,
        use_container_width=True
    )

    st.subheader("City-wise Performance")

    city_chart = px.bar(
        filtered_city,
        x="city",
        y="total_sales",
        color="total_sales",
        title="Sales by City",
        color_continuous_scale="Viridis"
    )

    st.plotly_chart(
        city_chart,
        use_container_width=True
    )

    st.subheader("Category Details")

    st.dataframe(
        filtered_category,
        use_container_width=True
    )

    st.subheader("City Details")

    st.dataframe(
        filtered_city,
        use_container_width=True
    )

# ==========================================
# TAB 3: CUSTOMER INTELLIGENCE
# ==========================================

with tab3:

    st.header("Customer Intelligence")

    avg_frequency = (
        customer_features["purchase_frequency"].mean()
    )

    avg_customer_revenue = (
        customer_features["total_sales"].mean()
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Customers",
        f"{customer_features['customer_id'].nunique():,}"
    )

    col2.metric(
        "Avg Purchase Frequency",
        f"{avg_frequency:.2f}"
    )

    col3.metric(
        "Avg Customer Revenue",
        f"₹{avg_customer_revenue:,.2f}"
    )

    st.divider()

    st.subheader("Top 10 Customers by Revenue")

    top_customers = customer_features.nlargest(
        10, "total_sales"
    )

    top_chart = px.bar(
        top_customers.sort_values("total_sales"),
        x="total_sales",
        y="customer_id",
        orientation="h",
        title="Top 10 Customers",
        color="total_sales"
    )

    st.plotly_chart(
        top_chart,
        use_container_width=True
    )

    st.subheader("Customer Purchase Frequency")

    frequency_chart = px.histogram(
        customer_features,
        x="purchase_frequency",
        nbins=20,
        title="Distribution of Customer Purchases"
    )

    st.plotly_chart(
        frequency_chart,
        use_container_width=True
    )

    st.subheader("Customer Revenue vs Profit")

    revenue_chart = px.scatter(
        customer_features,
        x="total_sales",
        y="total_profit",
        hover_data=[
            "customer_id",
            "purchase_frequency"
        ],
        title="Revenue and Profit Relationship"
    )

    st.plotly_chart(
        revenue_chart,
        use_container_width=True
    )

    st.subheader("Customer Details")

    st.dataframe(
        customer_features.sort_values(
            "total_sales",
            ascending=False
        ).head(20),
        use_container_width=True
    )

# ==========================================
# TAB 4: RFM SEGMENTATION
# ==========================================

with tab4:

    st.header("Customer RFM Segmentation")

    col1, col2 = st.columns(2)

    col1.metric(
        "Customer Segments",
        segment_summary["customer_segment"].nunique()
    )

    col2.metric(
        "RFM Customers",
        f"{rfm['customer_id'].nunique():,}"
    )

    st.divider()

    st.subheader("Customer Distribution by Segment")

    segment_chart = px.pie(
        segment_summary,
        names="customer_segment",
        values="customer_count",
        hole=0.45,
        title="Customer Segment Distribution"
    )

    st.plotly_chart(
        segment_chart,
        use_container_width=True
    )

    st.subheader("Revenue by Customer Segment")

    revenue_chart = px.bar(
        segment_summary,
        x="customer_segment",
        y="total_sales",
        color="total_sales",
        title="Sales Contribution by Segment"
    )

    st.plotly_chart(
        revenue_chart,
        use_container_width=True
    )

    st.subheader("RFM Segment Details")

    st.dataframe(
        segment_summary,
        use_container_width=True
    )

    st.subheader("Individual Customer RFM Scores")

    st.dataframe(
        rfm.head(20),
        use_container_width=True
    )

# ==========================================
# 8. BUSINESS INSIGHTS & RECOMMENDATIONS
# ==========================================

st.divider()

st.header("Business Insights & Recommendations")

# Largest customer segment

largest_segment = segment_summary.loc[
    segment_summary["customer_count"].idxmax()
]

st.subheader("1. Largest Customer Segment")

st.write(
    f"**{largest_segment['customer_segment']}** is the largest "
    f"customer segment, with "
    f"{int(largest_segment['customer_count']):,} customers."
)

# Highest revenue segment

top_revenue_segment = segment_summary.loc[
    segment_summary["total_sales"].idxmax()
]

st.subheader("2. Highest Revenue Segment")

st.write(
    f"**{top_revenue_segment['customer_segment']}** contributes "
    f"the highest revenue of "
    f"₹{top_revenue_segment['total_sales']:,.2f}."
)

# Business recommendations

st.subheader("3. Recommended Business Actions")

recommendations = {
    "Champions": (
        "Offer loyalty rewards and referral campaigns."
    ),
    "Loyal Customers": (
        "Introduce membership benefits to encourage retention."
    ),
    "Potential Loyalists": (
        "Use personalized offers to encourage repeat purchases."
    ),
    "New Customers": (
        "Improve onboarding and encourage a second purchase."
    ),
    "At Risk": (
        "Run targeted re-engagement campaigns."
    ),
    "Hibernating": (
        "Test win-back offers to reactivate inactive customers."
    )
}

for segment, recommendation in recommendations.items():

    st.markdown(
        f"- **{segment}:** {recommendation}"
    )

st.info(
    "These recommendations are proposed business actions "
    "based on customer segmentation, not measured campaign outcomes."
)

# ==========================================
# END OF SHOPSPHERE DASHBOARD
# ==========================================
