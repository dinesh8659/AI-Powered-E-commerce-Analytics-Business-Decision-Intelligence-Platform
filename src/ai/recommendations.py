from src.ai.evidence import delivery_review_finding


def generate_recommendation():

    finding = delivery_review_finding

    on_time_score = finding["on_time"]["average_score"]
    late_score = finding["late"]["average_score"]

    difference = round(on_time_score - late_score, 2)

    if late_score < on_time_score:

        recommendation = (
            "Investigate delivery delays and test improvements "
            "in delivery communication and fulfilment."
        )

    else:

        recommendation = (
            "Continue monitoring delivery performance "
            "and customer review scores."
        )

    return {
        "finding": finding["finding"],
        "on_time_score": on_time_score,
        "late_score": late_score,
        "score_difference": difference,
        "recommendation": recommendation,
        "caveats": finding["caveats"]
    }