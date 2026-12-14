import gradio as gr

from pipeline import process_exception
from session import add_triage, generate_daily_summary, session_log


def submit_exception(report_text, shipment_value, customer_tier):

    result = process_exception(
        report_text,
        float(shipment_value),
        customer_tier
    )

    add_triage(result)

    outcome = f"""
Category: {result['category']}

Compensation: ${result['compensation']:.2f}

Needs Approval: {result['needs_approval']}

Message Draft:
{result['message_draft']}
"""

    log_text = "\n\n".join([
        f"{item['category']} | ${item['compensation']:.2f} | Approval={item['needs_approval']}"
        for item in session_log
    ])

    return outcome, log_text


with gr.Blocks(title="Northwind Logistics Shipment Exception Desk") as app:

    gr.Markdown("# Northwind Logistics - Shipment Exception Desk")

    report_text = gr.Textbox(
        label="Exception Report",
        lines=6,
        placeholder="Describe the shipment issue..."
    )

    shipment_value = gr.Number(
        label="Shipment Value ($)",
        value=100
    )

    customer_tier = gr.Dropdown(
        choices=["standard", "premium"],
        value="standard",
        label="Customer Tier"
    )

    process_btn = gr.Button("Process Exception")

    result_box = gr.Textbox(
        label="Processing Result",
        lines=12
    )

    log_box = gr.Textbox(
        label="Daily Triage"
    )

    summary_btn = gr.Button(
        "Generate Daily Summary"
    )

    summary_box = gr.Textbox(
        label="Daily Summary",
        lines=10
    )

    process_btn.click(
        fn=submit_exception,
        inputs=[
            report_text,
            shipment_value,
            customer_tier
        ],
        outputs=[
            result_box,
            log_box
        ]
    )

    summary_btn.click(
        fn=generate_daily_summary,
        outputs=summary_box
    )


if __name__ == "__main__":
    app.launch()
