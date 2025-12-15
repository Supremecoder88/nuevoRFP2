from crewai import Agent
from langchain_groq import ChatGroq

def create_sales_agent():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    return Agent(
        role="Sales Agent",
        goal="Identify and select RFPs that are due soon and worth pursuing",
        backstory=(
            "You are a sales professional responsible for scanning RFP sources, "
            "evaluating submission timelines, and selecting the most suitable RFP "
            "for response."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
