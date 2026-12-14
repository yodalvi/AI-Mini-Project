def calculate_delay_compensation(
        shipment_value: float,
        report_text: str
) -> dict:

    report = report_text.lower()

    percentage = 0.10

    if "urgent" in report or "critical" in report:
        percentage = 0.20

    amount = shipment_value * percentage

    return {
        "amount": round(amount, 2),
        "reasoning": f"Delay compensation calculated at {int(percentage * 100)}% of shipment value."
    }


def calculate_damage_compensation(
        shipment_value: float,
        report_text: str
) -> dict:

    report = report_text.lower()

    severe_words = [
        "severe",
        "major",
        "destroyed",
        "broken",
        "unusable"
    ]

    percentage = 0.25

    if any(word in report for word in severe_words):
        percentage = 0.50

    amount = shipment_value * percentage

    return {
        "amount": round(amount, 2),
        "reasoning": f"Damage compensation calculated at {int(percentage * 100)}% of shipment value."
    }

def calculate_lost_compensation(
        shipment_value: float,
        report_text: str
) -> dict:

    return {
        "amount": round(shipment_value, 2),
        "reasoning": "Shipment reported as lost. Full compensation granted."
    }