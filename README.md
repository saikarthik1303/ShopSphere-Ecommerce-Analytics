# ShopSphere – E-Commerce Analytics & Intelligence Platform

An end-to-end e-commerce analytics project built using Python, Pandas, Streamlit and Power BI to analyze sales performance, customer behavior, product performance and business profitability.

## Project Overview

ShopSphere is an end-to-end analytics solution that transforms raw e-commerce data into meaningful business insights through data processing, exploratory data analysis, customer segmentation and interactive dashboards.

The project includes a Python-based Streamlit dashboard and an interactive Power BI report with advanced analytical features.

## Business Objectives

- Analyze overall sales and profit performance.
- Identify high-performing product categories.
- Understand customer purchasing behavior.
- Segment customers using RFM analysis.
- Identify valuable customers and retention opportunities.
- Monitor business performance through interactive dashboards.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas, NumPy | Data manipulation |
| Matplotlib, Seaborn | Exploratory data visualization |
| Streamlit | Interactive web dashboard |
| Power BI | Business intelligence and reporting |
| DAX | Analytical calculations and KPIs |
| Jupyter Notebook | Data exploration and experimentation |

## Project Structure

```text
ecommerce-analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebook/
├── src/
├── dashboard/
│   ├── streamlit_app/
│   │   └── app.py
│   └── powerbi/
│       └── ShopSphere.pbix
│
├── reports/
├── Visualizations/
├── .gitignore
└── README.md
```

## Dataset Overview

The project uses nine synthetic e-commerce datasets:

- Customers
- Products
- Orders
- Payments
- Shipping
- Returns
- Reviews
- Marketing
- Inventory

The order dataset contains approximately 150,000 records.

## Key Project Features

### 1. Data Processing & EDA
- Data loading and cleaning
- Missing-value and duplicate checks
- Exploratory data analysis
- Feature engineering
- Business performance analysis

### 2. Customer Intelligence
- Customer purchase frequency
- Average order value
- Customer revenue analysis
- Customer segmentation
- Customer lifetime value indicators

### 3. RFM Analysis
- Recency
- Frequency
- Monetary value
- RFM scoring
- Customer segmentation into Champions, Loyal Customers, Potential Loyalists, New Customers, At Risk and Hibernating

### 4. Streamlit Dashboard
Interactive dashboard covering:
- Executive Overview
- Sales Analysis
- Customer Intelligence
- RFM Segmentation

### 5. Power BI Dashboard
Interactive business intelligence report featuring:
- Executive Overview
- Customer Intelligence
- RFM Segmentation
- Sales & Product Analysis
- Customer 360 Details
- Product 360 Details
- Category 360 Details

Advanced features include DAX measures, time intelligence, dynamic Top N analysis, interactive tooltips and drill-through navigation.

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Revenue | ₹763.15 Crore |
| Total Profit | ₹110.86 Crore |
| Total Orders | 150,000 |
| RFM Customers | 24,941 |
| Profit Margin | 14.53% |

*Metrics are based on the project's synthetic dataset.*

## Run the Streamlit Dashboard

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ecommerce-analytics
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run dashboard/streamlit_app/app.py
```

## Power BI Report

Open `dashboard/powerbi/ShopSphere.pbix` using Power BI Desktop to explore the interactive report.

## Project Outcome

ShopSphere demonstrates an end-to-end analytics workflow, from raw data processing and customer analytics to interactive business intelligence dashboards.

**Developed as a hands-on Data Analytics portfolio project.**
