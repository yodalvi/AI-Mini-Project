from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import llm

CLASSIFY_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You triage shipment exception reports for a logistics company.

        Read the report and classify it into exactly one category:

        delayed
        damaged
        lost
        unknown

        Reply with a single word only.
        """
    ),
    (
        "human",
        "{report_text}"
    ),
])

classify_chain = CLASSIFY_PROMPT | llm | StrOutputParser()


ESCALATE_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You write a short note to a shipment exception manager.

        Summarize the report, category, and reasoning.
        Explain why approval is needed.

        Keep it to 2-3 concise sentences.
        """
    ),
    (
        "human",
        """
        Report:
        {report_text}

        Category:
        {category}

        Proposed Compensation:
        ${amount:.2f}

        Reasoning:
        {reasoning}
        """
    ),
])

escalate_chain = ESCALATE_PROMPT | llm | StrOutputParser()


from langchain_core.prompts import ChatPromptTemplate

EMAIL_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Write a professional customer-service email.

        Explain:
        - Shipment issue
        - Compensation amount
        - Resolution

        Be concise and polite.
        """
    ),
    (
        "human",
        """
        Report:
        {report_text}

        Category:
        {category}

        Compensation:
        ${amount:.2f}

        Reasoning:
        {reasoning}
        """
    ),
])

draft_email_chain = EMAIL_PROMPT | llm | StrOutputParser()