# Application layer

The application will be developed after core metrics and analytical workflows are validated.

## Planned components

- Streamlit interface for selected business metrics, filters and explanations.
- FastAPI endpoints only where a separate API adds value.
- Optional grounded AI assistant for business Q&A or Text-to-SQL, introduced after the metric layer is stable.

## Requirements

- Use environment variables for secrets.
- Validate inputs and handle errors clearly.
- Show the source, definition and reporting period for returned metrics.
- Do not execute arbitrary model-generated SQL against production systems.
- Restrict database access to read-only, allow-listed operations where applicable.
- Evaluate AI outputs against known questions and expected results.
- Document limitations and avoid presenting generated suggestions as guaranteed outcomes.
