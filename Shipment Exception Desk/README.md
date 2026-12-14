# 🚚 Shipment Exception Desk

An AI-powered shipment exception triage system built with LangChain and Gradio.

The application automates the manual review process for shipment exceptions by:

- Classifying shipment issues
- Calculating compensation
- Determining whether human approval is required
- Drafting customer emails automatically
- Escalating high-value or unclear cases to managers
- Generating daily operational summaries

---

# 📌 Problem Statement

Logistics companies receive shipment exception reports such as:

- Delayed shipments
- Damaged shipments
- Lost shipments

Traditionally, operations analysts manually:

1. Read reports
2. Categorize issues
3. Calculate compensation
4. Draft customer responses
5. Escalate complex cases

This project automates the entire workflow using LangChain and rule-based business logic.

---

# 🏗️ Architecture

```text
Customer Report
       │
       ▼
Classification Chain
       │
       ▼
Determine Category
(delayed/damaged/lost/unknown)
       │
       ▼
Compensation Calculator
       │
       ▼
Escalation Decision
       │
 ┌─────┴─────┐
 │           │
 ▼           ▼
Email      Manager
Draft      Escalation
       │
       ▼
Daily Triage Log
       │
       ▼
Daily Summary
```

---

# 🛠️ Technologies Used

- Python
- LangChain
- OpenAI / Groq LLM
- Gradio
- python-dotenv

---

# 📂 Project Structure

```text
Shipment Exception Desk
│
├── app.py
├── chain.py
├── pipeline.py
├── session.py
├── tools.py
├── llm.py
├── requirements.txt
├── README.md
└── .env
```

---

# ⚙️ Compensation Rules

## Delayed Shipment

| Condition | Compensation |
|------------|-------------|
| Normal Delay | 10% |
| Urgent/Critical Delay | 20% |

## Damaged Shipment

| Condition | Compensation |
|------------|-------------|
| Minor Damage | 25% |
| Severe Damage | 50% |

## Lost Shipment

| Condition | Compensation |
|------------|-------------|
| Lost Shipment | 100% |

---

# 🚦 Escalation Rules

### Standard Customer

Escalate if:

```text
Compensation > $200
```

### Premium Customer

Escalate if:

```text
Compensation > $100
```

### Always Escalate

```text
Unknown / Unclassifiable reports
```

---

# 🖥️ User Interface

## Initial Screen

![Home Screen](before.png)

Users can:

- Enter shipment exception details
- Enter shipment value
- Select customer tier
- Submit for automated processing

---

## Damage Claim Processing

![Damage Claim](damage01.png)

The system:

- Classifies the report
- Calculates compensation
- Determines approval requirements
- Drafts customer communication

---

## Daily Summary Report

![Daily Summary](dailyreport.png)

The dashboard generates:

- Total compensation paid
- Escalation rate
- Costliest category
- Daily processing statistics

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yodalvi/AI-Mini-Project.git
```

## Navigate to Project

```bash
cd "Shipment Exception Desk"
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
.\venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file:

```text
OPENAI_API_KEY=your_api_key
```

or

```text
GROQ_API_KEY=your_api_key
```

---

# ▶️ Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:7860
```

---

# 📊 Sample Test Cases

### Delay

```text
Shipment arrived 2 days late.
```

Expected:

```text
Category: delayed
Compensation: 10%
```

---

### Damage

```text
Package arrived broken and unusable.
```

Expected:

```text
Category: damaged
Compensation: 50%
```

---

### Lost Shipment

```text
Shipment was lost in transit.
```

Expected:

```text
Category: lost
Compensation: 100%
```

---

# 🔮 Future Enhancements

- Wrong item shipped category
- Persistent database storage
- Customer history analysis
- Escalation analytics dashboard
- Email integration
- Retry mechanism for uncertain classifications

---

# 👨‍💻 Author

**Yogita Dalvi**

GitHub: https://github.com/yodalvi
