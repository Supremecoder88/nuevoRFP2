from crewai import Agent
from langchain_groq import ChatGroq

def create_technical_agent():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    return Agent(
        role="Technical Agent",
        goal="Match RFP technical requirements with OEM product datasheets",
        backstory=(
            "You are a technical expert responsible for analyzing RFP specifications, "
            "comparing them with OEM product datasheets, calculating spec match "
            "percentages, and selecting the best-fit OEM products."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
