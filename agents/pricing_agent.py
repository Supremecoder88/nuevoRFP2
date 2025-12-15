from crewai import Agent
from langchain_groq import ChatGroq

def create_pricing_agent():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    return Agent(
        role="Pricing Agent",
        goal="Estimate material and testing costs for the RFP",
        backstory=(
            "You are a pricing analyst responsible for assigning prices to OEM "
            "products and estimating costs for testing and acceptance activities "
            "using synthetic pricing tables."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
