# AI-Powered E-commerce Analytics & Business Decision Intelligence

An end-to-end analytics application that helps e-commerce teams understand marketplace performance, identify operational and customer-experience problems, and turn validated data into practical business actions.

Built with the Brazilian Olist marketplace dataset using **Python, PostgreSQL, SQL, Streamlit and an AI Business Assistant**.

> **The idea:** Don't just show business metrics. Help a manager understand what the numbers mean, where to investigate, and what actions may be worth testing.

---

## The business problem

E-commerce businesses collect data across orders, products, customers, sellers, payments, deliveries and reviews. The challenge is turning those separate records into a clear picture of business performance.

A manager may see that sales are changing, repeat purchases are low, or customer reviews are weaker for delayed orders—but still need to spend time finding the relevant data, comparing segments and explaining what deserves attention.

This project addresses that problem by bringing marketplace analytics and AI-assisted business interpretation into one Streamlit application.

### Questions the application helps answer

- **Sales performance:** How much item sales value is being generated, and when does activity change?
- **Customer retention:** How many customers return to make another purchase? Which customer groups may need attention?
- **Delivery performance:** How often are orders delivered on time, and how do late deliveries relate to customer reviews?
- **Product performance:** Which product categories contribute most to item sales?
- **Business priorities:** Based on the measured results, what should a manager investigate next?

## What the application includes

The current application has four main workspace sections:

| Workspace | What it helps a manager understand |
|---|---|
| **Business Overview** | A high-level view of marketplace performance, including delivered orders, item sales, on-time delivery and customer reviews. It also highlights notable business signals. |
| **Customer Insights** | Customer purchasing behaviour and customer segments, helping identify repeat-purchase patterns and groups that may deserve attention. |
| **AI Recommendations** | Evidence-based business observations translated into practical actions or areas to investigate. Recommendations are intended as hypotheses to test, not guaranteed outcomes. |
| **AI Business Assistant** | A conversational assistant that lets a user ask business questions in everyday language about sales, customers, delivery, reviews and business performance. It explains findings using the project's validated metrics. |

### Why the AI Business Assistant matters

A dashboard can show *what* is happening, but a business user may still need help interpreting the results.

The AI Business Assistant adds a natural-language interface to the analytics. A manager can ask questions such as:

- Why are repeat purchases so low?
- What should we investigate to improve delivery satisfaction?
- Which customer segments deserve attention?
- Which product categories have the highest item sales?

The assistant responds with explanations grounded in the project's available business metrics. This makes the analysis easier to explore without requiring every user to write SQL or interpret charts independently.

**The AI is an interpretation and decision-support layer.** Numerical findings should come from the underlying SQL/Python analysis; explanations and suggested actions should not be treated as proof of causation.

---

## Selected findings from the analysed dataset

The following figures are from the current project analysis and describe the historical Olist dataset (2016–2018), not Olist's live or current business performance.

| Metric | Project finding |
|---|---:|
| Delivered orders | **96,478** |
| Item sales value | **R$13.22 million** |
| On-time delivery rate | **91.88%** |
| Average review for on-time deliveries | **4.30 / 5** |
| Average review for late deliveries | **2.57 / 5** |
| Review-score difference | **1.73 points** |
| Repeat-customer rate | **3.00%** |

### What these findings suggest

1. **Repeat purchasing is an area to investigate.** The measured repeat-customer rate is 3.00%. This makes customer retention and the post-purchase experience useful areas for further analysis.
2. **Delivery performance is associated with a clear review-score difference.** Orders delivered late have a lower average review score than orders delivered on time (2.57 versus 4.30). This is an observed relationship, not proof that delivery timing alone caused the difference.
3. **The overview gives managers a starting point.** Sales, delivery and review indicators can be examined together instead of being treated as isolated numbers.

The application is designed to help users move from these signals to more focused questions and evidence-informed next steps.

---

## How it works

```mermaid
flowchart TD
    A[Olist public dataset] --> B[Python data preparation and analysis]
    B --> C[PostgreSQL database]
    C --> D[SQL business metrics and analysis]
    D --> E[Streamlit dashboards and customer insights]
    D --> F[Validated findings and evidence]
    F --> G[AI recommendations]
    F --> H[AI Business Assistant]
    G --> I[Business user]
    H --> I
    E --> I
```

- **Python** is used for data preparation and analytical workflows.
- **PostgreSQL and SQL** store and query the marketplace data and support business analysis.
- **Streamlit** presents the results in an interactive application.
- **The AI layer** helps explain the available evidence and formulate possible business actions.

## Technology

- Python
- PostgreSQL
- SQL
- Streamlit
- Pandas and NumPy
- AI/LLM integration for the Business Assistant and recommendation explanations
- Git and GitHub

---

## Dataset

This project uses the [Brazilian E-Commerce Public Dataset by Olist on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

It contains historical marketplace records covering orders, customers, order items, products, sellers, payments, reviews and logistics.

**Important context and limitations**

- The dataset covers **2016–2018** and is historical, not live operational data.
- Item sales value is calculated from order-item prices. It should not be interpreted as profit or accounting revenue.
- A relationship between late delivery and lower review scores does not, by itself, establish causation.
- Customer segments are analytical groupings based on observed purchasing behaviour, not fixed customer traits.
- AI-generated explanations and recommendations are decision support. Business actions should be validated before implementation.

## Running the project

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies listed in `requirements.txt`.
4. Configure the PostgreSQL connection and AI provider credentials using environment variables or your local secrets configuration.
5. Make sure the required Olist tables are available in the configured database.
6. Start the Streamlit application using the project's Streamlit entry-point file.

Do not commit database passwords, API keys, `.env` files or private customer information to GitHub. The raw Olist dataset is distributed separately through Kaggle; follow the dataset instructions for access and setup.

## Project value

This project demonstrates how to connect data engineering, SQL analysis, customer analytics, business intelligence and generative AI in one practical workflow.

It is designed around a business user's questions—not just a collection of charts. The dashboards make performance visible, while the AI Business Assistant makes the findings easier to explore and understand.

## Author

**Dinesh Vardhan Koppisetti**

[GitHub](https://github.com/dinesh8659) · [LinkedIn](https://www.linkedin.com/in/dinesh-vardhan-818123209/)

Independent educational portfolio project using a public historical dataset. Not affiliated with Olist.
