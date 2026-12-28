from src.ai.recommendations import generate_recommendation
from src.ai.prompt import create_prompt
from src.ai.gemini_client import ask_gemini


def generate_ai_analysis():

    evidence = generate_recommendation()

    prompt = create_prompt(evidence)

    analysis = ask_gemini(prompt)

    return {
        "evidence": evidence,
        "analysis": analysis
    }
