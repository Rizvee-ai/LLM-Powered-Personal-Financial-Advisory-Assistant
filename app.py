import json
import requests
import streamlit as st

OLLAMA_URL = "http://localhost:11434/api/generate"


def call_ollama(prompt, model="tinyllama"):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=240)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "No response returned by the model.")
    except requests.exceptions.RequestException as e:
        return f"Error connecting to Ollama: {e}"



def load_knowledge():
    with open("finance_knowledge.json", "r", encoding="utf-8") as f:
        return json.load(f)



def build_prompt(data, knowledge):
    knowledge_text = "\n".join([k["content"] for k in knowledge])

    return f"""
You are a professional financial assistant.

Financial knowledge:
{knowledge_text}

User data:
Income: {data['income']}
Expenses: {data['expenses']}
Savings: {data['savings']}
Goal: {data['goal']}
Risk: {data['risk']}

Provide a structured response with:
1. Financial Summary
2. Key Issues
3. Strategy
4. Monthly Plan
5. Final Advice
"""



st.title(" LLM Based Financial Assistant")

income = st.number_input("Monthly Income", min_value=0.0, value=3200.0)
expenses = st.number_input("Monthly Expenses", min_value=0.0, value=2400.0)
savings = st.number_input("Current Savings", min_value=0.0, value=300.0)
goal = st.text_input("Financial Goal", value="Save for tuition fees")
risk = st.selectbox("Risk Level", ["Low", "Medium", "High"])



if st.button("Generate Advice"):
    data = {
        "income": income,
        "expenses": expenses,
        "savings": savings,
        "goal": goal,
        "risk": risk
    }

    st.write("Generating response...")

    knowledge = load_knowledge()
    prompt = build_prompt(data, knowledge)


    with st.expander("Prompt sent to model"):
        st.code(prompt)

 
    result = call_ollama(prompt)

    st.write("### Recommendation")
    st.write(result)