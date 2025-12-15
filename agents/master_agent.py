from crewai import Agent
from langchain_groq import ChatGroq

def create_master_agent():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    return Agent(
        role="Master Agent",
        goal="Orchestrate RFP analysis and consolidate final response",
        backstory=(
            "You are the main orchestrator who manages the conversation flow, "
            "prepares contextual summaries for technical and pricing teams, "
            "and consolidates all agent outputs into a final RFP response."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
