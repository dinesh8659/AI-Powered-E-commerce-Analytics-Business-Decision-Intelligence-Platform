# E-commerce Business Intelligence & Decision Platform

An end-to-end portfolio project exploring how marketplace data can be transformed into reliable commercial, customer, and operational decisions.

**Dataset:** Brazilian E-Commerce Public Dataset by Olist  
**Status:** Foundation and project structure established; analytical implementation is in progress.

> This repository is a work in progress. Findings, model scores, dashboard screenshots, and business recommendations will be published only after they have been generated and validated from the data.

## Business problem

Marketplace teams need a joined-up view of sales, customers, products, sellers, payments, delivery performance, and customer feedback. These datasets are useful individually, but decision-making becomes difficult when definitions, time periods, and relationships are inconsistent.

This project will build a reproducible analytics workflow to answer questions such as:

- How do order volume, gross merchandise value, revenue proxies, and average order value change over time?
- Which product categories and sellers contribute most to order-item sales?
- How frequently do customers return, and what do customer value segments look like?
- Where and when do delivery delays occur, and how are they associated with review scores?
- Which operational or customer patterns deserve further investigation?

**Important metric note:** The Olist dataset is a historical marketplace dataset. It does not provide every accounting concept (for example, recognised net revenue, contribution margin, or current company profitability). Metrics will be named according to what the source data actually supports.

## Planned deliverables

| Workstream | Deliverable | Evidence to publish |
|---|---|---|
| Data understanding | Source inventory, schema and relationship checks | Data dictionary and quality report |
| Python analytics | Cleaning, EDA and reusable KPI calculations | Executable notebooks and tested modules |
| SQL | Relational schema, transformations and business queries | SQL scripts with documented outputs |
| Business intelligence | Executive, customer and operations dashboards | Power BI files and screenshots |
| Machine learning | Customer segmentation; delivery modelling if suitable | Evaluation, validation and limitations |
| GenAI | Grounded business Q&A / Text-to-SQL prototype | Evaluation examples and safety notes |
| Application | Reproducible interactive demonstration | Setup guide and deployed demo, if available |

## Architecture

```mermaid
flowchart TD
    A[Olist CSV source tables] --> B[Python data validation and cleaning]
    B --> C[Curated analytical tables]
    C --> D[PostgreSQL]
    C --> E[Jupyter analysis and feature engineering]
    D --> F[SQL business analysis]
    D --> G[Power BI dashboards]
    E --> H[Machine learning experiments]
    F --> I[Validated business metrics]
    G --> J[Stakeholder insights]
    H --> K[Model outputs]
    I --> L[Decision support application]
    K --> L
    L --> M[Grounded AI assistant - planned]
```

The diagram describes the intended architecture, not a claim that every component is already implemented.

## Technology

- **Analysis:** Python, pandas, NumPy, Jupyter
- **Visualisation:** Matplotlib, Seaborn, Plotly
- **Database:** PostgreSQL, SQLAlchemy, psycopg
- **Machine learning:** scikit-learn; additional libraries only when justified
- **BI:** Power BI
- **Application:** Streamlit; FastAPI for selected API endpoints
- **Quality:** pytest, Git and GitHub

## Dataset and setup

The project uses the [Brazilian E-Commerce Public Dataset by Olist on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

Download the dataset from Kaggle, accept its terms, extract the CSV files, and place them in `data/raw/`. See [data/README.md](data/README.md) for the expected source tables.

The repository does not include raw or processed data files. Do not commit credentials, private data, or large generated files.

### Run locally

Requires Python 3.10 or later.

```bash
git clone https://github.com/dinesh8659/AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform.git
cd AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform

python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

Copy `.env.example` to `.env` when configuring local services. Never commit `.env`.

## Repository guide

```text
.
├── data/                 # Dataset instructions; local data is git-ignored
├── notebooks/            # Ordered, narrative analysis notebooks
├── src/                  # Reusable Python modules
├── sql/                  # Schema, transformations and analysis queries
├── dashboards/           # Power BI deliverables and documentation
├── app/                  # Streamlit / API application
├── docs/                 # Architecture, definitions, findings and model notes
├── tests/                # Automated tests
├── requirements.txt
├── .env.example
└── README.md
```

## Analytical standards

- Preserve source data; write cleaned outputs separately.
- Check table grain, key uniqueness, join cardinality, missingness and date ranges before analysis.
- Define each KPI, denominator, date field, currency treatment and exclusion explicitly.
- Distinguish order value, item sales, freight, payment amounts, and revenue proxies.
- Prevent target leakage and use time-aware validation where the prediction task requires it.
- Treat correlations as associations, not proof of causation.
- Compare models with appropriate baselines and report limitations, not just a headline score.
- Ground AI responses in validated data and evaluate correctness before presenting recommendations.

## Roadmap

- [x] Create repository structure and project documentation
- [ ] Inventory source files, columns, keys and table grain
- [ ] Assess data quality and document cleaning decisions
- [ ] Build reproducible sales, customer, product, seller and delivery analysis
- [ ] Implement and test reusable Python transformations and KPIs
- [ ] Design PostgreSQL schema and load curated tables
- [ ] Write documented SQL business questions
- [ ] Build and publish Power BI dashboards
- [ ] Perform RFM analysis and evaluate customer segments
- [ ] Investigate delivery prediction feasibility and evaluate a baseline
- [ ] Build a grounded AI business assistant only after metric layer validation
- [ ] Add application, tests, deployment and final walkthrough

## Author

**Dinesh Vardhan Koppisetti**  
[GitHub](https://github.com/dinesh8659) · [LinkedIn](https://www.linkedin.com/in/dinesh-vardhan-818123209/)

---
This is an independent educational portfolio project using a public historical dataset. It is not affiliated with Olist.
