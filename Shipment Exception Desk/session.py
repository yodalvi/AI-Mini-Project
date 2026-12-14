from collections import defaultdict

session_log = []


def add_triage(result: dict):
    session_log.append(result)


def generate_daily_summary():

    if not session_log:
        return "No exceptions processed yet."

    total_compensation = sum(
        item["compensation"]
        for item in session_log
    )

    escalations = sum(
        1
        for item in session_log
        if item["needs_approval"]
    )

    escalation_rate = (
        escalations / len(session_log)
    ) * 100

    category_totals = defaultdict(float)

    for item in session_log:
        category_totals[item["category"]] += item["compensation"]

    costliest_category = max(
        category_totals,
        key=category_totals.get
    )

    return f"""
Total Exceptions: {len(session_log)}

Total Compensation Paid:
${total_compensation:.2f}

Escalation Rate:
{escalation_rate:.1f}%

Costliest Category:
{costliest_category}

Category Cost:
${category_totals[costliest_category]:.2f}
"""