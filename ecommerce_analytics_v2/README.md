# 🛒 Ecommerce Analytics End-to-End Project (ETL + MySQL + Power BI)

## 📌 Project Overview  
This project is an end-to-end data analytics pipeline for an ecommerce business.  
The goal was to clean raw data, transform it using Python, store it in MySQL, and finally visualize insights in Power BI.

This project demonstrates skills in:
- Python (Pandas, NumPy)
- ETL Pipeline Development  
- SQL (MySQL Workbench)  
- Data Modeling (Star Schema)  
- Power BI Dashboarding  

---

## 🏗️ Project Architecture  


---

## 🔄 ETL Process (What I Built)

### 1️⃣ Extract  
Data was loaded from raw CSV files:
- customers_v2.csv  
- orders_v2.csv  
- products_v2.csv  
- regions_v2.csv  

### 2️⃣ Transform  
Using Python (Pandas):
- Cleaned missing values  
- Standardized dates  
- Calculated:
  - Revenue  
  - Cost  
  - Profit  
  - Profit margin  
  - Order month & year  
- Joined tables into a fact table  

### 3️⃣ Load  
Data was loaded into MySQL tables:
- dim_customers_v2  
- dim_products_v2  
- fact_orders_v2  

---

## 🗄️ Data Model (Star Schema)

Fact Table:
- fact_orders_v2  

Dimension Tables:
- dim_customers_v2  
- dim_products_v2  

Relationships:
- fact_orders.customer_id → dim_customers.customer_id  
- fact_orders.product_id → dim_products.product_id  

---

## 📊 Power BI Dashboard Features  

My dashboard includes:
- Total Revenue (Card)  
- Total Profit (Card)  
- Total Orders (Card)  
- Monthly Revenue Trend (Line Chart)  
- Top 5 Products by Revenue (Bar Chart)  
- Profit by Category (Column Chart)  
- Orders by Payment Mode (Pie Chart)  

---

## 🛠️ Tools Used  

- Python (Pandas, NumPy)  
- MySQL Workbench  
- Power BI Desktop  
- VS Code  
- GitHub  

---

## 👨‍💻 Author  

**Siddharth Yadav**  
Aspiring Data Analyst  

📧 Email: siddharthyadav200411@gmail.com  
🔗 LinkedIn: https://www.linkedin.com/in/siddharth-yadav-996ab7353?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app
🐙 GitHub: https://github.com/ssiddharthh 

