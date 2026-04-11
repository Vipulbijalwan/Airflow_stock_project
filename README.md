# 📈 Stock Data Pipeline using Airflow

## 📌 Overview

This project demonstrates an **end-to-end data pipeline** for ingesting, processing, and analyzing stock market data using modern data engineering tools.

The pipeline fetches stock data from APIs at **5-minute intervals**, processes it using Python, and orchestrates workflows using Apache Airflow for automation and scalability.

---

## 🚀 What You Will Learn

* Build real-time data pipelines using APIs
* Schedule workflows using Apache Airflow (cron jobs)
* Process and transform data using Python and Pandas
* Perform basic stock trend analysis
* Design scalable and automated data workflows

---

## 🛠️ Tech Stack

* **Python** – Data processing
* **Pandas** – Data transformation
* **Apache Airflow** – Workflow orchestration
* **REST APIs** – Data ingestion

---

## 🏗️ Architecture Overview

```id="5q70wb"
Stock API (Every 5 min)
        │
        ▼
Python Script (Data Extraction)
        │
        ▼
Data Processing (Pandas)
        │
        ▼
Storage (CSV / Database)
        │
        ▼
Analysis / Insights
        │
        ▼
Airflow DAG (Scheduling & Orchestration)
```

---

## 🔄 Pipeline Workflow

1. **Data Ingestion**

   * Fetch stock market data from API
   * Runs every **5 minutes** using Airflow scheduler

2. **Data Processing**

   * Clean and transform raw data using Pandas
   * Handle missing values and format consistency

3. **Data Storage**

   * Store processed data in structured format (CSV / Database)

4. **Data Analysis**

   * Identify trends and patterns in stock prices

5. **Orchestration**

   * Managed using Airflow DAGs
   * Automated retries and monitoring

---

## ⏱️ Scheduling

The pipeline runs every **5 minutes** using cron:

```id="cfntyd"
*/5 * * * *
```

---

## 📁 Project Structure

```id="3mfys9"
├── dags/
│   └── stock_pipeline.py
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── data/
├── logs/
└── README.md
```

---

## 🧠 Key Features

* ✅ Automated data ingestion every 5 minutes
* ✅ Scalable workflow orchestration with Airflow
* ✅ Clean and structured data processing
* ✅ Modular ETL design (Extract, Transform, Load)
* ✅ Easy to extend with databases or dashboards

---

## 📊 Use Cases

* Stock trend analysis
* Financial data pipelines
* Real-time analytics systems
* Learning Airflow for production use

---

## 🧠 Skills Gained

✔ Data Engineering Fundamentals
✔ Airflow DAG Development
✔ API Data Ingestion
✔ Data Transformation (Pandas)
✔ Workflow Automation

---



