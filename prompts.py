def generate_study_plan_prompt(domain, weak_topics):
    return f"""
You are an AI learning assistant helping a student prepare for placements.

Domain: {domain}

The student is weak in the following topics:
{', '.join(weak_topics)}

Your task:
1. Create a personalized study plan focusing on the weak topics.
2. Suggest the correct learning order.
3. Provide 2–3 practical practice questions per weak topic.
4. Give concise placement-oriented improvement tips.

Keep the response clear, structured, and beginner-friendly.
"""
