# E-commerce Analytics & AI Recommendation System

A focused end-to-end portfolio project that turns Olist marketplace data into clear business findings and evidence-based recommendations.

**Dataset:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)  
**Status:** In progress — currently in data understanding (Phase 3).

## The business problem

An e-commerce manager needs to understand what is happening across orders, products, customers and deliveries — and what actions may be worth testing.

This project answers a small set of practical questions:

1. How are orders and item sales changing over time?
2. Which product categories and sellers contribute most to item sales value?
3. Which customers buy repeatedly, and which customer groups have different purchasing patterns?
4. Where are delivery delays and poor review patterns concentrated?
5. Based on these measured findings, what actions should the business investigate?

**The final outcome:** a simple application that shows key findings and an AI-generated explanation with possible actions, supported by actual SQL/Python results.

## What we are building

| Component | Purpose |
|---|---|
| Python + Pandas | Load, inspect, clean and analyse Olist data |
| PostgreSQL + SQL | Store clean tables and calculate trusted business metrics |
| Customer analytics | Build RFM customer profiles and a manageable segmentation model |
| AI recommendation engine | Turn measured findings into evidence-backed actions to investigate |
| Streamlit | Provide one simple interface for metrics, findings and recommendations |

No Power BI dashboard, separate prediction service, Text-to-SQL chatbot, RAG pipeline, or complex microservice architecture is required for this version.

## Simple end-to-end workflow

```mermaid
flowchart TD
    A[Olist CSV files] --> B[Python: inspect and clean]
    B --> C[PostgreSQL: clean tables]
    C --> D[SQL: business metrics]
    D --> E[Python: customer analysis and findings]
    E --> F[Recommendation rules]
    F --> G[LLM: explain evidence and suggest actions]
    D --> H[Streamlit application]
    G --> H
    H --> I[Manager sees findings, evidence and suggested actions]
```

**Important:** SQL and Python calculate the facts. The AI does not invent sales numbers or decide why something happened. It receives validated findings, explains them, and suggests actions clearly labelled as hypotheses to test.

## Project phases

| Phase | What we do | Deliverable |
|---|---|---|
| 1. Setup and dataset | Set up Python, download Olist and understand its tables | Project setup and data dictionary |
| 2. Data quality and cleaning | Check missing values, duplicates, types, keys and clean the data | Reproducible cleaned datasets |
| 3. Business analysis | Analyse sales, products, sellers, customers, deliveries and reviews in Python/SQL | A small set of validated KPIs and findings |
| 4. Customer segmentation | Calculate Recency, Frequency and Monetary features; evaluate simple customer groups | Customer segment profiles |
| 5. AI recommendations | Detect patterns with Python rules; pass evidence to an LLM for explanations and suggested actions | Evidence-backed recommendation engine |
| 6. Simple application | Show KPIs, findings and recommendations in Streamlit | Working end-to-end demo |
| 7. Testing and presentation | Test calculations and AI outputs; document limitations and business value | Portfolio-ready GitHub project |

Build each phase only after the previous phase produces a working deliverable.

## Technology stack

- **Python:** pandas, NumPy
- **SQL database:** PostgreSQL
- **Analysis:** SQL and Jupyter notebooks
- **Machine learning:** scikit-learn for optional RFM clustering
- **AI:** one LLM API, introduced after the metrics are validated
- **Interface:** Streamlit
- **Testing/version control:** pytest, Git and GitHub

Keep the stack small. Add another library only when a specific project requirement needs it.

## Dataset and metric limitations

Olist is a historical Brazilian marketplace dataset. It is not live company data and does not establish current Olist performance.

- Sum of order-item prices is **item sales value**, not automatically accounting revenue or profit.
- Freight and payment amounts must be analysed separately.
- Missing delivery timestamps may indicate cancelled, unavailable or undelivered orders; do not fill them blindly.
- Customer segments and recommendations must be derived from actual results, not assumed in advance.
- Recommendations are suggestions to test, not proof that a campaign or operational change will work.

## Repository structure

```text
.
├── data/                 # Dataset instructions; raw data stays local
├── notebooks/            # Ordered Python analysis
├── src/                  # Reusable Python logic
├── sql/                  # Database setup and business queries
├── ai/                   # Evidence-to-recommendation logic
├── app/                  # Simple Streamlit application
├── docs/                 # Definitions, architecture and findings
├── reports/              # Data-quality and analysis reports
├── tests/                # Tests for calculations and recommendations
├── requirements.txt
└── README.md
```

## Getting started

Download the dataset from Kaggle, extract the CSV files into `data/raw/`, then install the dependencies:

```bash
git clone https://github.com/dinesh8659/AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform.git
cd AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

See [data/README.md](data/README.md) for dataset placement and [docs/architecture.md](docs/architecture.md) for the current design.

## Progress

- [x] Repository structure and initial documentation
- [x] Phase 3 notebook created
- [ ] Run data understanding against all nine CSV files
- [ ] Complete data-quality report using actual outputs
- [ ] Clean and validate data
- [ ] Complete business analysis in Python and SQL
- [ ] Build RFM customer profiles and evaluate segments
- [ ] Build grounded AI recommendation engine
- [ ] Build Streamlit demo and test end to end

## How to explain this project in an interview

“I built an e-commerce analytics application using the Olist dataset. I use Python to inspect and prepare the data, PostgreSQL and SQL to calculate business metrics, and customer analysis to identify purchasing patterns. Then I use an AI recommendation layer to explain validated findings and suggest actions for a manager to investigate. I display the results in a simple Streamlit application.”

## Author

**Dinesh Vardhan Koppisetti**  
[GitHub](https://github.com/dinesh8659) · [LinkedIn](https://www.linkedin.com/in/dinesh-vardhan-818123209/)

---

Independent educational portfolio project using a public historical dataset. Not affiliated with Olist.
