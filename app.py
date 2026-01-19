import streamlit as st
from questions import QUESTIONS
from agent import get_ai_recommendations

# Page configuration
st.set_page_config(page_title="AI Learning Gap Assistant", layout="centered")

st.title("AI Learning Gap Identifier & Personalized Study Assistant")

st.write(
    """
    This AI-powered assistant helps placement aspirants identify their learning gaps
    and provides personalized study recommendations.
    """
)

st.divider()

domain = st.selectbox(
    "Select a Learning Domain:",
    list(QUESTIONS.keys())
)

st.divider()

responses = {}

if domain:
    st.subheader("Diagnostic Questions")

    for i, q in enumerate(QUESTIONS[domain]):
        st.write(f"**Q{i+1}. {q['question']}**")

        options = ["Select an answer"] + q["options"]

        responses[q["question"]] = st.radio(
            "Choose an answer:",
            options,
            index=0,
            key=f"{domain}_{i}"
        )

        st.divider()

    if st.button("Submit Answers"):
        if "Select an answer" in responses.values():
            st.warning("Please answer all questions before submitting.")
        else:
            weak_topics = set()
            strong_topics = set()

            for q in QUESTIONS[domain]:
                if responses[q["question"]] == q["answer"]:
                    strong_topics.add(q["topic"])
                else:
                    weak_topics.add(q["topic"])

            st.subheader("Diagnostic Result")

            if weak_topics:
                st.error("⚠️ Areas Needing Improvement")
                for topic in weak_topics:
                    st.write(f"- {topic}")

                st.divider()
                st.subheader("📘 Personalized AI Study Plan")

                with st.spinner("AI is generating your personalized study plan..."):
                    ai_output = get_ai_recommendations(domain, list(weak_topics))

                st.markdown(ai_output)

            else:
                st.success("🎉 Excellent! No major learning gaps detected.")

            if strong_topics:
                st.subheader("Strong Areas")
                for topic in strong_topics:
                    st.write(f"- {topic}")
