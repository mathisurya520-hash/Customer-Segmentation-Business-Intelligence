
# Customer Segmentation & Business Intelligence

An end-to-end Data Science and Business Intelligence project that analyzes online retail transactions, segments customers using RFM Analysis and K-Means Clustering, and presents business insights through interactive dashboards.

## Project Overview

This project helps businesses understand customer purchasing behaviour, identify high-value customers, analyze sales performance, and support data-driven decisions.

## Objectives

- Analyze online retail transaction data.
- Clean and preprocess raw datasets.
- Perform Recency, Frequency and Monetary (RFM) analysis.
- Segment customers using K-Means Clustering.
- Build an interactive Streamlit dashboard.
- Integrate analytical datasets with MySQL.
- Develop a three-page Power BI dashboard.

## Technologies Used

- Python
- Pandas & NumPy
- Matplotlib & Seaborn
- Scikit-learn
- Plotly & Streamlit
- MySQL
- Power BI
- VS Code

## Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis
4. RFM Analysis
5. K-Means Customer Segmentation
6. Streamlit Dashboard Development
7. MySQL Database Integration
8. Power BI Dashboard Development

## Customer Segments

| Segment | Customers | Description |
|---|---:|---|
| At Risk / Low Value Customers | 2,672 | Customers with lower purchase frequency and spending |
| Loyal / High Value Customers | 1,666 | Customers with frequent purchases and higher spending |

Total Customers Analyzed: 4,338

## Streamlit Dashboard

The interactive dashboard includes:

- Business Overview
- Customer Segmentation
- Sales Analysis

## Power BI Dashboard

The Power BI report contains three pages:

1. Business Overview
2. Customer Segmentation & RFM Analysis
3. Sales Performance Analysis

## MySQL Integration

The following tables were imported successfully:

- retail_transactions – 392,692 rows
- customer_rfm – 4,338 rows
- customer_segments – 4,338 rows

Database: `customer_segmentation_db`

## Project Structure

```text
Customer_Segmentation_BI/
├── app.py
├── mysql_import.py
├── requirements.txt
├── README.md
├── data/
│   ├── cleaned_online_retail.csv
│   ├── rfm_customer_data.csv
│   └── final_customer_segments.csv
├── powerbi/
│   └── Customer_Segmentation_Business_Intelligence.pbix
└── src/
```

## How to Run the Streamlit App

1. Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/Customer-Segmentation-Business-Intelligence.git
```

2. Navigate to the project folder:

```bash
cd Customer-Segmentation-Business-Intelligence
```

3. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

4. Run the application:

```bash
py -m streamlit run app.py
```

## Dataset

Online Retail dataset from the UCI Machine Learning Repository.

## Results

- Processed 392,692 retail transactions.
- Analyzed 4,338 unique customers.
- Identified two customer segments using K-Means.
- Built an interactive Streamlit dashboard.
- Integrated three analytical tables into MySQL.
- Developed a three-page Power BI dashboard.

## Author

Data Science & Business Intelligence Project
