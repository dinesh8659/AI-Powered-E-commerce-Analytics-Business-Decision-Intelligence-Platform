# Olist E-commerce Analytics & Business Decision Support

An interactive Streamlit application that turns the Brazilian Olist marketplace dataset into business insights about sales, customers, delivery performance and customer experience — with a Groq-powered AI assistant to help users explore the findings in plain language.

> **In one sentence:** I built a business-facing analytics app that helps an e-commerce manager move from scattered marketplace data to measurable performance signals, focused investigation questions and practical actions to test.

## The business problem I addressed

E-commerce operations generate data across orders, customers, products, sellers, payments, deliveries and reviews. Looking at each table or metric separately makes it harder for a manager to understand the overall customer and operational picture.

For example:
- Are customers coming back to buy again, or is purchasing mostly one-time?
- Which product categories and regions contribute most to item sales?
- Where are customers and sellers located, and how do orders flow between states?
- How does delivery performance vary, and how are late deliveries associated with customer reviews?
- Once a pattern is found, what should the business investigate next?

**The problem is not a lack of data; it is the effort required to connect the data, interpret the patterns and turn them into a clear next step.**

## What I built

I developed a four-part analytics application:

| Application area | What it does | Business value |
|---|---|---|
| **Business Overview** | Summarises delivered orders, item sales, on-time delivery and review performance; shows monthly trends and key signals. | Gives a manager a quick view of marketplace performance. |
| **Customer Insights** | Supports filters for customer state, product category and purchase date; explores customer and seller geography, regional flows, customer spending, repeat purchases and RFM segments. | Helps identify customer groups, regional patterns and retention questions for further investigation. |
| **AI Recommendations** | Presents a selected delivery/review finding and uses an LLM to explain its business relevance, suggest an action to test and describe limitations. | Makes an analytical finding easier to translate into a testable business action. |
| **AI Business Assistant** | Answers natural-language questions about sales, customers, delivery, reviews and product categories using metrics calculated from the loaded dataset. | Lets a business user explore the analysis without writing Python or SQL queries. |

## What the analysis found

The application analyses historical Olist marketplace records from **2016–2018**. These are findings from that dataset, not live or current Olist business metrics.

| Finding | Result |
|---|---:|
| Delivered orders | **96,478** |
| Item sales value | **R$13.22 million** |
| On-time delivery rate | **91.88%** |
| Average review score for on-time deliveries | **4.30 / 5** |
| Average review score for late deliveries | **2.57 / 5** |
| Difference between review averages | **1.73 points** |
| Repeat-customer rate | **3.00%** |

### What these results mean for a business

**1. Customer retention deserves attention.**  
The observed repeat-customer rate is 3.00% among customers with delivered orders, using the project's definition of a repeat customer as someone with more than one delivered order. This gives a manager a reason to investigate the post-purchase experience, product fit and retention activity. It does not explain why customers did not return.

**2. Late delivery is associated with weaker customer reviews.**  
The average review score is 2.57 for late deliveries and 4.30 for on-time deliveries — a 1.73-point difference. This is a useful customer-experience signal. It does **not** prove that delivery timing alone caused the lower scores; other factors may also affect reviews.

**3. Sales and geography need to be viewed together with customer behaviour.**  
Monthly sales, category performance, customer-state comparisons and customer-to-seller flows help users ask more focused questions about where marketplace activity is concentrated.

### What I solved — and what I did not claim to solve

| Solved in this project | Not claimed |
|---|---|
| Brought nine related marketplace datasets into one interactive analytics experience. | A live connection to Olist systems or real-time monitoring. |
| Made key sales, delivery, review and customer metrics explorable. | A production forecasting or predictive-retention model. |
| Surfaced a measurable delivery/review difference and a low repeat-purchase rate for investigation. | Proof that late delivery causes poor reviews, or an explanation of the root cause of churn. |
| Added AI-assisted explanations and natural-language exploration grounded in available project metrics. | An autonomous agent that executes business changes or guarantees revenue improvements. |

## How it works

The current application version uses CSV files and Pandas for its runtime data pipeline. It does **not** require a PostgreSQL server to run.

```mermaid
flowchart TD
    A["Olist public dataset<br/>9 CSV files"] --> B["Pandas data loading"]
    B --> C["Data cleaning and preparation"]
    C --> D["Business metrics and analysis"]
    D --> E["Streamlit dashboards"]
    D --> F["Validated evidence and business context"]
    F --> G["Groq LLM<br/>GPT-OSS-20B"]
    G --> H["AI explanations and chat responses"]
    E --> I["Business user"]
    H --> I
```

### Data preparation

The Python preparation layer:
- Loads the nine Olist CSV datasets.
- Converts relevant order, shipping and review date columns to datetime.
- Fills missing product category labels with `Unknown`.
- Removes duplicate review records by `review_id`.
- Flags delivered orders with missing delivery dates and payment rows with invalid installment values.
- Derives delivery timing, delivery duration, monthly sales and customer purchase summaries in the application.

### AI design

The AI features use the Groq API with the `openai/gpt-oss-20b` model.

- Python calculates the project metrics and prepares the evidence/context.
- The model generates explanations in natural language.
- Prompts instruct the assistant not to invent figures, causes or unavailable data.
- Recommendations are hypotheses to test, not guaranteed outcomes.

The AI Business Assistant receives a defined set of calculated business metrics and caveats. It is not a general-purpose SQL agent and does not run arbitrary database queries.

## Technology

- **Language and analysis:** Python, Pandas, NumPy
- **Application:** Streamlit
- **Visualisation:** Plotly, PyDeck
- **Generative AI:** Groq API, GPT-OSS-20B
- **Configuration:** python-dotenv
- **Version control:** Git, GitHub

**Implementation note:** SQL and PostgreSQL were explored in the wider project workflow, but the currently published Streamlit application reads the included CSV files directly. PostgreSQL is not a runtime dependency of this version.

## Dataset

Source: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

The repository includes nine CSV files covering:
- Customers
- Orders
- Order items
- Products
- Sellers
- Payments
- Reviews
- Geolocation
- Product-category translation

The source data represents a historical marketplace period (2016–2018). Please refer to the dataset provider's terms and attribution requirements when reusing the data.

## Run the application locally

### 1. Clone the repository

```bash
git clone https://github.com/dinesh8659/AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform.git
cd AI-Powered-E-commerce-Analytics-Business-Decision-Intelligence-Platform
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the AI key

Create a local file named `.env` in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from the [Groq Console](https://console.groq.com/keys). The dashboard can be explored without generating AI responses; the AI features require a valid key.

Do not commit `.env`, API keys or other credentials.

### 5. Start Streamlit

```bash
streamlit run app.py
```

The app expects all nine CSV files in the `Data/` directory. They are included in this repository.

## Deploy on Streamlit Community Cloud

1. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/).
2. Create an app from this GitHub repository.
3. Select branch `main` and entry point `app.py`.
4. Add the following to the app's **Secrets** settings:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

5. Deploy the application.

Streamlit Community Cloud uses the repository's `requirements.txt` to install Python dependencies.

## Repository structure

```text
.
├── app.py                       # Streamlit application and page logic
├── requirements.txt             # Python dependencies
├── Data/                        # Nine Olist source CSV files
└── src/
    ├── ai/
    │   ├── analyze.py            # AI analysis orchestration
    │   ├── evidence.py           # Selected evidence and caveats
    │   ├── gemini_client.py      # Groq client and model call
    │   ├── prompt.py             # Evidence-based analysis prompt
    │   └── recommendations.py    # Recommendation logic
    └── data/
        ├── load_data.py          # CSV loading
        ├── clean_data.py         # Data preparation
        └── quality_checks.py     # Dataset quality summary
```

## Limitations and future improvements

- The source dataset is historical; the application is for retrospective analysis, not live operational decisions.
- Item sales are the sum of order-item prices. They exclude freight and must not be interpreted as profit or accounting revenue.
- Delivery and review comparisons are descriptive associations, not causal estimates.
- RFM groups are descriptive segments, not predictions of future customer behaviour.
- AI output depends on the supplied evidence and the external model response; users should validate recommendations before acting.
- The current app loads CSV files into memory. A production deployment with larger or regularly refreshed data would benefit from a managed database, automated data pipeline, authentication, monitoring and tests.
- Future work could add reproducible automated tests, a refreshed data pipeline, cohort-based retention analysis and evaluation of recommendation quality against measured business outcomes.

## Author

**Dinesh Vardhan Koppisetti**

[GitHub](https://github.com/dinesh8659) · [LinkedIn](https://www.linkedin.com/in/dinesh-vardhan-818123209/)

Independent educational portfolio project using a public historical dataset. Not affiliated with Olist.
