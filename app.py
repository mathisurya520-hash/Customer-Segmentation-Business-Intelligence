
import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIG
st.set_page_config(
    page_title="Customer Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# LOAD DATA
@st.cache_data
def load_data():
    sales = pd.read_csv("data/cleaned_online_retail.csv")
    segments = pd.read_csv("data/final_customer_segments.csv")
    sales["InvoiceDate"] = pd.to_datetime(sales["InvoiceDate"])
    return sales, segments

df, rfm = load_data()

# TITLE
st.title("🛍️ Customer Segmentation & Business Intelligence")
st.caption("Retail Analytics | RFM Analysis | K-Means Clustering")

# SIDEBAR
st.sidebar.title("Dashboard Navigation")
page = st.sidebar.radio(
    "Select Dashboard",
    ["Business Overview", "Customer Segmentation", "Sales Analysis"]
)

# COMMON METRICS
total_customers = rfm["CustomerID"].nunique()
total_revenue = df["TotalAmount"].sum()
total_invoices = df["InvoiceNo"].nunique()
avg_order_value = total_revenue / total_invoices

# BUSINESS OVERVIEW
if page == "Business Overview":

    st.header("📈 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", f"{total_customers:,}")
    col2.metric("Total Revenue", f"£{total_revenue:,.2f}")
    col3.metric("Total Invoices", f"{total_invoices:,}")
    col4.metric("Average Order Value", f"£{avg_order_value:,.2f}")

    st.divider()

    st.subheader("Monthly Revenue Trend")

    monthly = df.copy()
    monthly["Month"] = monthly["InvoiceDate"].dt.to_period("M").astype(str)

    monthly_sales = monthly.groupby("Month", as_index=False)["TotalAmount"].sum()

    fig = px.line(
        monthly_sales,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Revenue"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Countries by Revenue")

    country_sales = (
        df.groupby("Country", as_index=False)["TotalAmount"]
        .sum()
        .sort_values("TotalAmount", ascending=False)
        .head(10)
    )

    fig2 = px.bar(
        country_sales,
        x="Country",
        y="TotalAmount",
        title="Revenue by Country"
    )
    st.plotly_chart(fig2, use_container_width=True)


# CUSTOMER SEGMENTATION
elif page == "Customer Segmentation":

    st.header("👥 Customer Segmentation")

    segment_counts = rfm["Segment"].value_counts().reset_index()
    segment_counts.columns = ["Segment", "Customers"]

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            title="Customer Segment Distribution",
            hole=0.45
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(
            segment_counts,
            x="Segment",
            y="Customers",
            title="Customers by Segment"
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("RFM Segment Summary")

    summary = rfm.groupby("Segment").agg(
        Customers=("CustomerID", "count"),
        Avg_Recency=("Recency", "mean"),
        Avg_Frequency=("Frequency", "mean"),
        Avg_Monetary=("Monetary", "mean")
    ).round(2)

    st.dataframe(summary, use_container_width=True)

    st.subheader("Explore Customer Segments")

    selected_segment = st.selectbox(
        "Choose a customer segment",
        rfm["Segment"].unique()
    )

    filtered = rfm[rfm["Segment"] == selected_segment]

    st.write(f"Customers in selected segment: {len(filtered):,}")
    st.dataframe(filtered.head(100), use_container_width=True)


# SALES ANALYSIS
elif page == "Sales Analysis":

    st.header("💰 Sales Analysis")

    col1, col2 = st.columns(2)

    with col1:
        product_sales = (
            df.groupby("Description", as_index=False)["TotalAmount"]
            .sum()
            .sort_values("TotalAmount", ascending=False)
            .head(10)
        )

        fig = px.bar(
            product_sales,
            x="TotalAmount",
            y="Description",
            orientation="h",
            title="Top 10 Products by Revenue"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        country_sales = (
            df.groupby("Country", as_index=False)["TotalAmount"]
            .sum()
            .sort_values("TotalAmount", ascending=False)
            .head(10)
        )

        fig2 = px.bar(
            country_sales,
            x="Country",
            y="TotalAmount",
            title="Top 10 Countries by Revenue"
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Sales Dataset Preview")
    st.dataframe(df.head(100), use_container_width=True)

st.divider()
st.caption("Customer Segmentation & Business Intelligence | Python • Pandas • Scikit-learn • Streamlit")
