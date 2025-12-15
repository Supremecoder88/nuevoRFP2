import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Crew, Task

from agents.sales_agent import create_sales_agent
from agents.technical_agent import create_technical_agent
from agents.pricing_agent import create_pricing_agent
from agents.master_agent import create_master_agent

# -------------------------------------------------
# CONFIG
# -------------------------------------------------
MOCK_MODE = os.getenv("MOCK_MODE") == "true"

# -------------------------------------------------
# CREATE AGENTS
# -------------------------------------------------
sales_agent = create_sales_agent()
technical_agent = create_technical_agent()
pricing_agent = create_pricing_agent()
master_agent = create_master_agent()

# =================================================
# TASK 1: SALES AGENT — IDENTIFY & SELECT RFP
# =================================================
sales_task = Task(
    description="""
You are the Sales Agent.

You are responsible for identifying RFPs that are due for submission
within the next THREE MONTHS and selecting ONE RFP to pursue.

Tasks:
1. Review identified RFPs and their due dates.
2. Select ONE RFP for response.
3. Prepare a structured summary.
4. Send the summary to the Master Agent.

IMPORTANT:
- Output MUST be a markdown table only.

TABLE FORMAT:

| Field | Value |
|------|-------|
| RFP Title | Electrical Control Panel Supply |
| Due Date | 15 March 2026 |
| RFP Source | Private Utility Client |
| Scope Summary | Supply of electrical control panels with FAT and SAT |
| Recommendation | Proceed |
| Key Risks | Site coordination for SAT |

End with:
"RFP summary sent to Master Agent."
""",
    agent=sales_agent,
    expected_output="Sales RFP selection summary table"
)

# =================================================
# TASK 2: MASTER AGENT — CONTEXTUAL SUMMARIES
# =================================================
master_context_task = Task(
    description="""
You are the Master Agent (Main Orchestrator).

Conversation Start:
"RFP analysis initiated."

You have received the RFP summary from the Sales Agent.

Tasks:
1. Validate the RFP selection.
2. Prepare TWO contextual summaries:
   a) Technical Summary for the Technical Agent
   b) Pricing & Testing Summary for the Pricing Agent

IMPORTANT:
- Output BOTH summaries as markdown tables only.

TECHNICAL SUMMARY TABLE:
| Parameter | Details |
|---------|---------|
| Product | Electrical Control Panel |
| Voltage | 230V |
| Power | 5 kW |
| Standards | ISO, CE |
| Quantity | 2 |

PRICING SUMMARY TABLE:
| Parameter | Details |
|---------|---------|
| Quantity | 2 |
| Tests Required | FAT, SAT |
| Commercial Risks | Site coordination |
""",
    agent=master_agent,
    expected_output="Contextual summaries for Technical and Pricing agents"
)

# =================================================
# TASK 3: TECHNICAL AGENT — SKU MATCHING
# =================================================
technical_task = Task(
    description="""
You are the Technical Agent.

You have received:
- RFP document
- Technical Summary from the Master Agent

Tasks:
1. Identify products in scope of supply.
2. Compare RFP specs with OEM product datasheets.
3. Recommend TOP 3 OEM SKUs.
4. Calculate Spec Match % (equal weight for all specs).
5. Prepare comparison tables.
6. Select BEST matching OEM SKU.
7. Send results to Master Agent and Pricing Agent.

IMPORTANT:
- Output ONLY markdown tables.

SCOPE OF SUPPLY:
| RFP Item | Description |
|---------|-------------|
| Item 1 | Electrical Control Panel |

OEM COMPARISON:
| RFP Item | OEM SKU | Voltage | Power | Standards | Spec Match % |
|---------|--------|--------|-------|-----------|--------------|
| Panel | SKU-101 | 230V | 5kW | ISO, CE | 100% |
| Panel | SKU-102 | 220V | 4.5kW | ISO | 66% |
| Panel | SKU-103 | 240V | 5kW | CE | 66% |

SELECTED SKU:
| RFP Item | Selected OEM SKU | Spec Match % |
|---------|------------------|--------------|
| Panel | SKU-101 | 100% |

End with:
"Technical recommendation sent to Master Agent and Pricing Agent."
""",
    agent=technical_agent,
    expected_output="OEM comparison and selected SKU tables"
)

# =================================================
# TASK 4: PRICING AGENT — COST ESTIMATION
# =================================================
pricing_task = Task(
    description="""
You are the Pricing Agent.

You have received:
- Pricing & Testing Summary from the Master Agent
- Product recommendation table from the Technical Agent

Tasks:
1. Assign unit prices using dummy pricing table.
2. Assign FAT and SAT costs using dummy services table.
3. Calculate total material and services cost.
4. Prepare consolidated pricing tables.
5. Send results to the Master Agent.

IMPORTANT:
- Output ONLY markdown tables.

MATERIAL PRICING:
| OEM SKU | Quantity | Unit Price | Total |
|--------|----------|------------|-------|
| SKU-101 | 2 | 1200 | 2400 |

TEST COSTS:
| Test | Cost |
|-----|------|
| FAT | 200 |
| SAT | 400 |

COST SUMMARY:
| Cost Type | Amount |
|----------|--------|
| Material Cost | 2400 |
| Services Cost | 600 |
| Grand Total | 3000 |

End with:
"Pricing details sent to Master Agent."
""",
    agent=pricing_agent,
    expected_output="Pricing and cost summary tables"
)

# =================================================
# TASK 5: MASTER AGENT — FINAL CONSOLIDATION
# =================================================
master_final_task = Task(
    description="""
You are the Master Agent.

You have received:
- Technical recommendation tables
- Pricing tables

Tasks:
1. Consolidate OEM SKUs, prices, and test costs.
2. Prepare final RFP response for submission.
3. End the conversation.

IMPORTANT:
- Output ONLY ONE markdown table.

FINAL RESPONSE TABLE:
| Section | Details |
|--------|---------|
| Selected OEM SKU | SKU-101 |
| Technical Compliance | 100% |
| Tests Included | FAT, SAT |
| Total Price | 3000 |
| Final Recommendation | Submit Bid |

End with:
"RFP analysis completed. Conversation closed."
""",
    agent=master_agent,
    expected_output="Final consolidated RFP response table"
)

# =================================================
# EXECUTION
# =================================================
if MOCK_MODE:
    print("\n================ SALES AGENT OUTPUT ================\n")
    print(sales_task.description)

    print("\n================ MASTER CONTEXT OUTPUT ================\n")
    print(master_context_task.description)

    print("\n================ TECHNICAL AGENT OUTPUT ================\n")
    print(technical_task.description)

    print("\n================ PRICING AGENT OUTPUT ================\n")
    print(pricing_task.description)

    print("\n================ MASTER AGENT FINAL OUTPUT ================\n")
    print(master_final_task.description)

else:
    crew = Crew(
        agents=[
            sales_agent,
            master_agent,
            technical_agent,
            pricing_agent
        ],
        tasks=[
            sales_task,
            master_context_task,
            technical_task,
            pricing_task,
            master_final_task
        ],
        process="sequential"
    )

    result = crew.kickoff()
    print("\n================ FINAL OUTPUT ================\n")
    print(result)
