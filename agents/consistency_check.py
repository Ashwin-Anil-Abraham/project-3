from agno.agent import Agent
from llm import model

consistency_checker = Agent(
    model=model,
    name="Consistency Checker",
    instructions=[
        """
        Check for contradictions.

        Check:
        - Dates
        - Locations
        - Numbers
        - Timeline consistency

        Output format:

        ISSUES FOUND:
        - issue

        CORRECTED TEXT:
        <improved text>
        """
    ]
)