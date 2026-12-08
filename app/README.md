# Streamlit application

The application is the final presentation layer for the project. Keep it as one small Streamlit app rather than splitting the project into multiple services.

## Planned screens

1. **Business overview:** selected order, item sales value, average order value and delivery KPIs.
2. **Customer insights:** repeat-purchase measures and RFM segment profiles.
3. **AI recommendations:** evidence observed in the data, why it matters, and possible actions to test.

## Recommendation workflow

1. SQL/Python calculates and validates the metrics.
2. Python rules identify patterns that meet documented thresholds.
3. The application packages the finding, comparison period and metric definition.
4. One LLM API explains the finding and suggests a relevant action.
5. The app displays the evidence beside the AI-generated suggestion.

## Guardrails

- Never ask the LLM to invent or calculate business metrics.
- Clearly separate measured facts from possible causes and suggested actions.
- Require the model to say when evidence is insufficient.
- Treat recommendations as hypotheses to test, not guaranteed improvements.
- Keep API keys in environment variables; never commit secrets.
- Handle API failures and show the underlying measured finding even if AI is unavailable.
- Test recommendations with representative findings and expected evidence.
