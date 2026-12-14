from chain import (
    classify_chain,
    escalate_chain,
    draft_email_chain
)
from tools import calculate_damage_compensation
from tools import calculate_delay_compensation
from tools import calculate_lost_compensation

STANDARD_ESCALATION_THRESHOLD = 200
PREMIUM_ESCALATION_THRESHOLD = 100

def process_exception(report_text:str , shipment_value:float, customer_tier:str) -> dict :
    log=[]

    raw_category = classify_chain.invoke({"report_text":report_text}).strip().lower()

    if raw_category =="delayed":
        category = "delayed"
        comp = calculate_delay_compensation(shipment_value, report_text)
    elif raw_category =="damaged":
        category ="damaged"
        comp = calculate_damage_compensation(shipment_value, report_text)
    elif raw_category =="lost":
        category="lost"
        comp = calculate_lost_compensation(shipment_value, report_text)
    else:
        category ="unknown"
        comp = {"amount":0.0, "reasoning": "could not classify report"}

    log.append(f"Classified as '{category}'")
    log.append(f"Compensation Calculated : ${comp['amount']:.2f}")

    threshold = PREMIUM_ESCALATION_THRESHOLD if customer_tier == "premium" else STANDARD_ESCALATION_THRESHOLD
   
    needs_approval = ( category == "unknown" or comp["amount"] > threshold )

    chain_input ={
        "report_text":report_text,
        "category" : category,
        "amount" : comp["amount"],
        "reasoning" : comp["reasoning"],
    }

    if needs_approval:
        message_draft = escalate_chain.invoke(chain_input)
        log.append("Escalated to manager for approval")
    else:
        message_draft = draft_email_chain.invoke(chain_input)
        log.append("Auto-resolved and customer email drafted")

    return {
        "report_text": report_text,
        "shipment_value":shipment_value,
        "customer_tier":customer_tier,
        "category":category,
        "compensation":comp["amount"],
        "compensation_reasoning":comp["reasoning"],
        "needs_approval":needs_approval,
        "message_draft":message_draft,
        "log":log,
    }

