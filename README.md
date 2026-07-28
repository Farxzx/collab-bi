# 📊 CollabBI

### Real-Time Collaborative Analytics Workspace

CollabBI is an interactive business intelligence dashboard built with Python and Streamlit. It allows analysts to explore sales data, monitor key business performance indicators, and collaborate by sharing insights in a centralized workspace.

The project combines data analytics and cloud-based collaboration using Supabase.

---

## 🚀 Live Demo

🌐 **Live Application:**

https://collab-bi-mhgqdnbpjydeudpnqihue8.streamlit.app/

---

## 📌 Project Overview

CollabBI is designed as a collaborative analytics workspace where multiple analysts can explore business data and share their observations.

The dashboard provides:

- Interactive sales analytics
- Key performance indicators
- Category-based filtering
- Sales and profit visualizations
- Shared analytics dataset
- Active analyst tracking
- Shared team insights
- Cloud-based data storage
- Automatic dashboard refresh

---

## ✨ Features

### 📊 Interactive Analytics Dashboard

The dashboard provides an overview of business performance through interactive metrics and visualizations.

### 💰 Key Performance Indicators

The application displays:

- Total Sales
- Total Profit
- Total Orders

These metrics update based on the selected category filters.

### 🔎 Category Filtering

Users can filter the dashboard by product category to analyze specific segments of the business.

### 📈 Data Visualizations

CollabBI includes interactive charts for:

- Sales Performance by Category
- Profit Performance by Category

The visualizations are built using Plotly.

### 📋 Shared Analytics Dataset

Users can view the filtered sales dataset directly inside the dashboard.

### 🟢 Active Analysts

Analysts can join the collaborative workspace using their name.

The application tracks analyst activity and displays currently active analysts.

### 💬 Shared Team Insights

Analysts can share business observations and insights with other members of the workspace.

For example:

> Technology has the highest sales in our dataset.

Shared insights are stored in Supabase and displayed in the collaboration workspace.

### 🔄 Automatic Refresh

The dashboard automatically refreshes periodically to keep collaboration and analyst presence information updated.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web dashboard and UI |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| Supabase | Cloud database and collaboration backend |
| PostgreSQL | Database storage through Supabase |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Project Structure

```text
collab-bi/
│
├── app.py
│
├── data/
│   └── sales.csv
│
├── utils/
│   ├── analytics.py
│   └── supabase_client.py
│
├── .gitignore
├── README.md
└── requirements.txt