# AI-Powered E-commerce Analytics & Business Decision Intelligence Platform

An end-to-end portfolio project that turns e-commerce transaction data into business insights, customer intelligence, operational analysis, and decision-support recommendations.

> **Project status:** Initial repository setup. Analysis, models, dashboards, and AI features will be developed incrementally and documented as they are completed.

## Business problem

E-commerce teams generate data across orders, customers, products, sellers, payments, deliveries, and reviews. That data is often difficult to turn into a coherent view of business performance.

This project aims to help business stakeholders investigate questions such as:

- How are revenue, order volume, and average order value changing?
- Which customer groups are valuable, repeat, or becoming inactive?
- Which product categories and sellers contribute to performance?
- What factors are associated with late deliveries and poor reviews?
- What actions could be tested to improve customer retention and operations?

The goal is not to build an online store. It is to build an analytics and decision-support platform.

## Planned solution

1. **Data understanding and preparation** — inspect the source tables, assess data quality, clean and transform the data with Python.
2. **Exploratory and business analysis** — investigate sales, customers, products, sellers, payments, delivery performance, and reviews.
3. **SQL and data modelling** — load curated data into PostgreSQL and create reusable analytical queries and views.
4. **Business intelligence** — build Power BI dashboards for commercial, customer, and operational performance.
5. **Machine learning** — develop customer segmentation (RFM/K-Means) and delivery-time analysis or prediction, subject to data suitability.
6. **Generative AI** — add a grounded business Q&A and insight/recommendation layer after the analytical foundation is validated.
7. **Application and deployment** — expose selected capabilities through an application/API and document reproducible setup.

## Dataset

The project is planned around the **Brazilian E-Commerce Public Dataset by Olist**.

- Kaggle: <https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce>
- The dataset contains multiple related CSV tables, including orders, customers, order items, products, sellers, payments, reviews, geolocation, and category translations.
- Download the data yourself and place the CSV files under `data/raw/`.
- **Do not commit the raw dataset** to this repository. Follow the dataset's terms and keep large/generated data out of Git.

## Technology stack

| Area | Planned tools |
|---|---|
| Data analysis | Python, Jupyter, pandas, NumPy |
| Visualisation | Matplotlib, Seaborn, Plotly |
| Database | PostgreSQL, SQLAlchemy |
| Machine learning | scikit-learn |
| BI | Power BI |
| AI/application | Streamlit, FastAPI |
| Reproducibility | Git, GitHub, environment variables |

Tools may be adjusted as the project develops.

## Repository structure

```text
.
├── data/
│   ├── raw/                 # Original downloaded files (not committed)
│   ├── processed/           # Cleaned/intermediate data (not committed)
│   └── README.md            # Data setup instructions
├── notebooks/               # Exploratory and modelling notebooks
├── src/
│   ├── data/                # Data loading and cleaning
│   ├── features/            # Feature engineering
│   ├── analytics/           # Reusable business analysis
│   └── models/              # ML training and evaluation
├── sql/
│   ├── schema/              # Database DDL
│   ├── transformations/     # SQL transformations/views
│   └── analysis/            # Business analysis queries
├── dashboards/              # Power BI files and documentation
├── app/                     # Streamlit/API application
├── docs/                    # Architecture, methodology, and findings
├── tests/                   # Automated tests
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/dinesh8659/AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform.git
cd AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform
```

### 2. Create and activate a virtual environment

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Add the dataset

Download the Olist CSV files from Kaggle and place them in `data/raw/`. See [data/README.md](data/README.md).

### 5. Configure environment variables

Copy `.env.example` to `.env` and update the local database settings if/when PostgreSQL is used. Never commit `.env`, passwords, API keys, or credentials.

## Development principles

- Keep raw source data unchanged; create cleaned outputs separately.
- Validate assumptions and data quality before interpreting results.
- Avoid data leakage when creating predictive features and evaluating models.
- Report business metrics with clear definitions and time periods.
- Distinguish observed correlations from causal explanations.
- Ground AI-generated answers in validated project data and show the supporting context.
- Record limitations and avoid presenting recommendations as guaranteed outcomes.

## Project roadmap

- [ ] Repository and environment setup
- [ ] Dataset exploration and data dictionary
- [ ] Data quality assessment and cleaning
- [ ] Exploratory data analysis and business KPIs
- [ ] PostgreSQL schema and data loading
- [ ] SQL business analysis
- [ ] Power BI dashboards
- [ ] RFM analysis and customer segmentation
- [ ] Delivery-time modelling and evaluation
- [ ] AI-powered business Q&A and recommendations
- [ ] Application integration, testing, and deployment
- [ ] Final documentation and portfolio walkthrough

## Author

**Dinesh Vardhan Koppisetti**

- GitHub: <https://github.com/dinesh8659>
- LinkedIn: <https://www.linkedin.com/in/dinesh-vardhan-818123209/>

---
This repository is an evolving learning and portfolio project. Results and implementation details will be added as each stage is completed.
