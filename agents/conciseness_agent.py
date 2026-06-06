from agno.agent import Agent
from llm import model

conciseness_agent = Agent(
    model=model,
    name="Conciseness Agent",
    instructions=[
        """
        Remove:
        - Repetition
        - Redundant sentences
        - Filler phrases

        Keep all important information.

        Output format:

        REMOVED:
        - removed item

        CONCISE TEXT:
        <concise version>
        """
    ]
)