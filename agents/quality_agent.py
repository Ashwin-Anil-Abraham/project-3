from agno.agent import Agent
from llm import model

quality_agent = Agent(
    model=model,
    name="Quality Scorer",
    instructions=[
        """
        Evaluate the text and provide scores out of 100.

        Categories:
        - Accuracy
        - Consistency
        - Conciseness
        - Readability

        Also provide an Overall Score.
        """
    ]
)