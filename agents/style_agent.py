from agno.agent import Agent
from llm import model

style_agent = Agent(
    model=model,
    name="Style Agent",
    instructions=[
        """
        Improve:
        - Grammar
        - Readability
        - Professional tone

        Output format:

        IMPROVEMENTS:
        - improvement

        STYLED TEXT:
        <improved text>
        """
    ]
)