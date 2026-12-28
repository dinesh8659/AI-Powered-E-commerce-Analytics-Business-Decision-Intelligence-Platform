delivery_review_finding = {
    "finding": "Late deliveries are associated with lower review scores",

    "metric": "average_review_score",

    "on_time": {
        "reviews": 87977,
        "average_score": 4.30
    },

    "late": {
        "reviews": 7632,
        "average_score": 2.57
    },

    "difference": 1.73,

    "definition": (
        "Average review score grouped by whether "
        "the delivered order arrived on time or late."
    ),

    "caveats": [
        "Association does not prove causation.",
        "Only orders with customer reviews are represented.",
        "Review counts are not the same as delivered order counts."
    ]
}