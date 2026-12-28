def create_prompt(evidence):

    prompt = f"""
You are an e-commerce business analyst.

Analyse only the validated business evidence provided below.

FINDING:
{evidence['finding']}

ON-TIME AVERAGE REVIEW SCORE:
{evidence['on_time_score']}

LATE AVERAGE REVIEW SCORE:
{evidence['late_score']}

SCORE DIFFERENCE:
{evidence['score_difference']}

PYTHON RECOMMENDATION:
{evidence['recommendation']}

DATA LIMITATIONS:
{evidence['caveats']}

YOUR TASKS:

1. Explain what the evidence tells us.
2. Explain why this finding matters to the business.
3. Suggest one practical action that the business could test.
4. Explain how success could be measured.
5. Discuss the limitations of the evidence.

IMPORTANT RULES:

- Do not invent statistics or numerical targets.
- Do not change or recalculate the supplied figures.
- Do not invent data fields or claim that unavailable metrics exist.
- Do not assume that NPS, real-time tracking or customer notification systems are available.
- Do not claim that correlation proves causation.
- Clearly distinguish observed findings from proposed actions.
- Treat every recommendation as a hypothesis that requires testing.
- If additional data is needed, explicitly mention it.
- Use clear, professional business language.
- Avoid unnecessary technical jargon.

STRUCTURE YOUR RESPONSE:

1. What the data tells us
2. Why this matters to the business
3. One practical action to test
4. How to measure success
5. Limitations

"""

    return prompt
