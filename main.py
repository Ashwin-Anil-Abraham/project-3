from agno.agent import Agent
from llm import model

from agents.fact_check import fact_checker
from agents.consistency_check import consistency_checker
from agents.conciseness_agent import conciseness_agent
from agents.style_agent import style_agent
from agents.final_reviewer import final_reviewer
from agents.quality_agent import quality_agent


base_agent = Agent(model=model)

query = input("Ask a question: ")

# Original Response
raw_response = base_agent.run(query)

print("\n" + "="*70)
print("ORIGINAL LLM RESPONSE")
print("="*70)
print(raw_response.content)

# FACT
fact_result = fact_checker.run(raw_response.content)

print("\n" + "="*70)
print("FACT CHECKING AGENT")
print("="*70)
print(fact_result.content)

try:
    fact_text = fact_result.content.split("CORRECTED TEXT:")[-1].strip()
except:
    fact_text = fact_result.content

#CONSISTENCY CHECK

consistency_result = consistency_checker.run(fact_text)

print("\n" + "="*70)
print("CONSISTENCY CHECKING AGENT")
print("="*70)
print(consistency_result.content)

try:
    consistency_text = consistency_result.content.split("CORRECTED TEXT:")[-1].strip()
except:
    consistency_text = consistency_result.content

#CONCISENESS

concise_result = conciseness_agent.run(consistency_text)

print("\n" + "="*70)
print("CONCISENESS AGENT")
print("="*70)
print(concise_result.content)

try:
    concise_text = concise_result.content.split("CONCISE TEXT:")[-1].strip()
except:
    concise_text = concise_result.content

#STYLE IMPROVEMENT

style_result = style_agent.run(concise_text)

print("\n" + "="*70)
print("STYLE IMPROVEMENT AGENT")
print("="*70)
print(style_result.content)

try:
    style_text = style_result.content.split("STYLED TEXT:")[-1].strip()
except:
    style_text = style_result.content

#FINAL REVIEW

final_result = final_reviewer.run(style_text)

print("\n" + "="*70)
print("FINAL REFINED RESPONSE")
print("="*70)
print(final_result.content)

#QUALITY SUMMARY
quality_result = quality_agent.run(final_result.content)

print("\n" + "="*70)
print("QUALITY EVALUATION")
print("="*70)
print(quality_result.content)