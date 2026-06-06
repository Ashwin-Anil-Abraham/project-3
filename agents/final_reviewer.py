from agno.agent import Agent
from llm import model

final_reviewer = Agent(
    model=model,
    name="Final Reviewer",
    instructions=[
        """
        Produce the final polished answer.

        Ensure:
        - Accurate
        - Consistent
        - Concise
        - Well written

        Return only the final answer.
        """
    ]
)