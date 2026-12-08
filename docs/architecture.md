# Project architecture

## Business objective

Help an e-commerce manager understand sales, customers, products and delivery performance, then turn validated findings into possible actions to investigate.

## Simple data flow

1. **Olist CSV files** — original historical source data.
2. **Python / Pandas** — inspect data quality, clean the tables and create analysis-ready datasets.
3. **PostgreSQL** — store the cleaned tables in one relational database.
4. **SQL and Python** — calculate a small set of documented KPIs and identify patterns.
5. **Customer analysis** — create RFM features and, if useful, evaluate simple customer clusters.
6. **Recommendation engine** — Python rules identify evidence-backed patterns; one LLM explains the evidence and suggests actions to test.
7. **Streamlit** — one simple interface presents KPIs, findings and recommendations.

```mermaid
flowchart TD
    A[Olist CSV files] --> B[Python data checks and cleaning]
    B --> C[PostgreSQL]
    C --> D[SQL KPIs]
    D --> E[Python analysis and RFM]
    E --> F[Evidence-based rules]
    F --> G[LLM explanation and recommendations]
    D --> H[Streamlit]
    G --> H
```

## Scope decisions

Included:
- Python, Pandas and SQL
- PostgreSQL as the database
- Sales, product, seller, customer, delivery and review analysis
- RFM customer analysis; clustering only if it adds a useful interpretation
- One LLM-powered recommendation feature
- One Streamlit application

Excluded from the core project:
- Power BI dashboards
- Separate delivery-time prediction model
- Text-to-SQL chatbot and RAG
- FastAPI microservice and Docker deployment
- Multiple ML models or multiple LLM providers

## AI guardrails

- SQL/Python calculate all numerical metrics.
- The LLM receives structured findings, metric definitions and relevant evidence — not unrestricted access to the raw database.
- Ask the model to separate measured facts from possible explanations.
- Recommendations must be labelled as suggestions to test.
- If evidence is insufficient, the model must say so.
- Save example inputs and outputs and test them against expected evidence.

## Implementation status

- Repository structure and documentation: created.
- Phase 3 data-understanding notebook: created; it still needs to be run against the user's local dataset.
- Data-quality findings: pending execution.
- Cleaning, database, analysis, segmentation, AI and Streamlit: not yet implemented.

Update this page as each component is actually built and tested.
