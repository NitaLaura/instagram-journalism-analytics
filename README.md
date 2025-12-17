# Instagram Journalism Analytics

## 📌 Project Overview
This project is an end-to-end data analytics pipeline designed to analyze the growth and performance of a public journalism Instagram account.

The goal is to design a scalable analytics architecture that transforms raw Instagram data into actionable insights for audience growth, content optimization, and editorial decision-making.

---

## 🎯 Objectives
- Automate Instagram data collection using Meta Graph API
- Store and model data in a cloud data warehouse (BigQuery)
- Build interactive dashboards using Looker Studio
- Generate data-driven insights to increase reach, engagement, and follower growth
- Serve as a real-world professional data analytics portfolio project

---

## 🧱 Architecture
Instagram (Meta Graph API)  
→ Python (ETL Pipeline)  
→ Google BigQuery (Data Warehouse)  
→ Looker Studio (Dashboards)

---

## 🗄️ Data Warehouse
- Platform: Google BigQuery
- Dataset: `instagram_analytics`
- Data location: US
- Table expiration: disabled
- Encryption: Google-managed keys

---

## 🛠️ Tech Stack
- Python (ETL and data processing)
- Meta Graph API
- Google BigQuery
- Looker Studio
- GitHub Actions (automation)
- SQL (analytics and modeling)

---

## 🔐 Security & Cost Control
- Google Cloud free tier enabled
- Monthly global budget configured (`total_expenses`)
- Dedicated BigQuery budget configured (`bigquery_expenses`)
- Budget alerts triggered on real spend (50%, 80%, 100%)
- BI Engine, Reservations, and advanced BigQuery services intentionally disabled to prevent unnecessary costs

---

## 📊 Key Metrics (Initial)
- Engagement Rate
- Follower Conversion Rate
- Reach per Content Type
- Video Retention Index
- Posting Time Performance

---

## 🧱 Data Model

### Tables
- `media`: Static metadata for posts and reels
- `media_insights`: Time-series metrics per media item
- `account_insights`: Daily account-level metrics
- `followers_daily`: Daily follower count snapshot

### Design Decisions
- Normalized metrics to support historical analysis
- Time-based modeling for trend and growth tracking
- Separation between static content data and dynamic performance metrics

### Schema Design Notes
- STRING fields are intentionally unbounded, following BigQuery best practices for analytical workloads.
- Data validation and normalization are handled at the ETL layer.

### Partitioning Strategy
- All time-series tables are partitioned by event date (daily granularity)
- Partition filters are enforced to prevent full table scans and reduce costs
- Static metadata tables are intentionally not partitioned

---

## 📘 Data Dictionary
A complete and concise data dictionary is available in `data_dictionary.md`, documenting all tables and fields used in the analytics model.

---

## 🚀 Project Status
- Google Cloud project and BigQuery dataset created
- Data warehouse tables and partitioning configured
- Budget and cost alerts configured
- ETL pipeline implementation in progress

---

## 📈 Next Steps
- Create BigQuery datasets and tables
- Implement automated ETL pipeline
- Build Looker Studio dashboards
- Extract insights and recommendations
