# 📊 Sales Data Analysis & Reporting using Python

## 🔍 Project Overview
This project demonstrates an end-to-end sales data analysis workflow using Python.
The objective is to clean raw sales data, generate key business KPIs, visualize insights,
and export a final Excel report — similar to real-world reporting tasks in global companies.

This project is designed as a **portfolio project for Remote / International Data Analyst roles**.

---

## 🛠 Tools & Technologies
- Python
- pandas
- matplotlib
- Excel (Final reporting)

---

## 📁 Dataset Description
- Multiple monthly sales CSV files (`sales_*.csv`)
- Product target & category lookup table (`targets.csv`)

> Note: All datasets are mock / anonymized and used for demonstration purposes only.

---

## ⚙️ Project Workflow
1. Load and combine multiple CSV files using `glob`
2. Clean and validate raw data:
   - Removed duplicates
   - Handled missing and invalid values
   - Converted data types
3. Merged sales data with product targets (Excel VLOOKUP equivalent)
4. Generated KPI summaries:
   - Product-wise total sales
   - Category-wise sales contribution
5. Created visualizations to communicate insights
6. Exported final analysis into an Excel report

---

## 📈 Key Business Insights
- Identified the top-performing product based on total sales
- Analyzed category-level contribution to overall revenue
- Cleaned inconsistent sales data to ensure accurate reporting
- Built a repeatable reporting process for monthly analysis

---

## 📊 Visual Outputs

### 🔹 Total Sales per Product
![Sales by Product](output/sales_by_product.png)

### 🔹 Sales Distribution by Category
![Sales by Category](output/sales_by_category.png)

---

## 📂 Output Files
- 📄 **Portfolio_Report.xlsx**
  - Product-wise sales summary
  - Category-wise sales summary
- 📊 Visualization images for reporting & presentation

---

## 🚀 How to Run This Project

```bash
pip install -r requirements.txt
python analysis.py
