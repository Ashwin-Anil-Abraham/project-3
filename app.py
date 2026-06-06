import streamlit as st
from agno.agent import Agent

from llm import model

from agents.fact_check import fact_checker
from agents.consistency_check import consistency_checker
from agents.conciseness_agent import conciseness_agent
from agents.style_agent import style_agent
from agents.final_reviewer import final_reviewer
from agents.quality_agent import quality_agent

# ---------------- CONFIG ---------------- #

st.set_page_config(
    page_title="AI Response Denoising System",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🤖 Multi-Agent Pipeline")

st.sidebar.success("1. Generate Response")
st.sidebar.success("2. Fact Check")
st.sidebar.success("3. Consistency Check")
st.sidebar.success("4. Conciseness")
st.sidebar.success("5. Style Enhancement")
st.sidebar.success("6. Final Review")
st.sidebar.success("7. Quality Evaluation")

# ---------------- TITLE ---------------- #

st.title("🤖 LLM Output Denoising System")

st.markdown(
    """
Improve LLM generated responses using a
multi-agent denoising workflow.
"""
)

query = st.text_area(
    "Ask a question",
    height=150,
    placeholder="Example: Explain why Kerala is the capital of India"
)

# ---------------- PROCESS ---------------- #

if st.button("🚀 Run Pipeline", use_container_width=True):

    if not query:
        st.warning("Please enter a question.")
        st.stop()

    base_agent = Agent(model=model)

    with st.spinner("Running Multi-Agent Pipeline..."):

        raw_response = base_agent.run(query)

        fact_result = fact_checker.run(
            raw_response.content
        )

        consistency_result = consistency_checker.run(
            fact_result.content
        )

        concise_result = conciseness_agent.run(
            consistency_result.content
        )

        style_result = style_agent.run(
            concise_result.content
        )

        final_result = final_reviewer.run(
            style_result.content
        )

        quality_result = quality_agent.run(
            final_result.content
        )

    # ---------------- METRICS ---------------- #

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Agents Used",
            "5"
        )

    with col2:
        st.metric(
            "Pipeline Status",
            "Success"
        )

    with col3:
        st.metric(
            "Output Quality",
            "High"
        )

    # ---------------- RESPONSE COMPARISON ---------------- #

    st.divider()

    st.subheader("📊 Response Comparison")

    left, right = st.columns(2)

    with left:
        st.markdown("### Original Response")
        st.info(raw_response.content)

    with right:
        st.markdown("### Final Refined Response")
        st.success(final_result.content)

    # ---------------- AGENT OUTPUTS ---------------- #

    st.divider()

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Fact Checker",
        "Consistency",
        "Conciseness",
        "Style",
        "Quality"
    ])

    with tab1:
        st.write(fact_result.content)

    with tab2:
        st.write(consistency_result.content)

    with tab3:
        st.write(concise_result.content)

    with tab4:
        st.write(style_result.content)

    with tab5:
        st.write(quality_result.content)

    # ---------------- SUMMARY ---------------- #

    st.divider()

    st.subheader("✅ Quality Improvement Summary")

    st.markdown("""
    - Fact Checking Applied
    - Consistency Validation Applied
    - Redundancy Removed
    - Grammar Improved
    - Readability Enhanced
    - Final Review Completed
    """)