from agno.agent import Agent
from llm import model

fact_checker = Agent(
    model=model,
    name="Fact Checker",
    instructions=[
        """
        Review the response carefully.

        Find:
        - Factual errors
        - Hallucinations
        - Unsupported claims

        Output format:

        ISSUES FOUND:
        - issue 1
        - issue 2

        CORRECTED TEXT:
        <corrected text>
        """
    ]
)