import json
import random
from datetime import datetime

# Optional: OpenAI client
# pip install openai
import openai

# -----------------------------
# Load JSON data
# -----------------------------
with open("participants.json") as f:
    participants = json.load(f)

with open("races.json") as f:
    races = json.load(f)

with open("results.json") as f:
    results = json.load(f)

with open("series.json") as f:
    series_list = json.load(f)

# -----------------------------
# Helper functions
# -----------------------------
def get_participant_name(pid):
    p = next((x for x in participants if x["participant_id"] == pid), None)
    return f"{p['first_name']} {p['last_name']}" if p else "Unknown"

def get_race_by_name(race_name):
    return next((r for r in races if r["race_name"].lower() == race_name.lower()), None)

def get_series_by_name(series_name):
    return next((s for s in series_list if s["series_name"].lower() == series_name.lower()), None)

def get_results_for_race(race):
    return [r for r in results if r["race_id"] == race["race_id"]]

def build_rag_context(race_name=None, series_name=None):
    context = ""
    if race_name:
        race = get_race_by_name(race_name)
        if not race:
            return "Race not found."
        race_results = get_results_for_race(race)
        context += f"Race: {race['race_name']}\n"
        for r in race_results:
            context += f"- {get_participant_name(r['participant_id'])}"
            if r["team"]:
                context += f" (Team: {r['team']})"
            context += f" - Finish Time: {r['finish_time']}\n"
    elif series_name:
        s = get_series_by_name(series_name)
        if not s:
            return "Series not found."
        winner = get_participant_name(s['overall_winner'])
        context += f"Series: {s['series_name']}\nOverall Winner: {winner}\n"
    else:
        context += "Provide race or series name to retrieve data."
    return context

# -----------------------------
# LLM query function
# -----------------------------
def ask_llm(user_question, context):
    prompt = f"""
You are an assistant for a race management system.
Use the following context to answer the question truthfully.

Context:
{context}

Question:
{user_question}

Answer:
"""
    # Example using OpenAI
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        temperature=0,
        max_tokens=150
    )
    return response.choices[0].text.strip()

# -----------------------------
# Example Usage
# -----------------------------
user_question = "Who won Series 1?"
context = build_rag_context(series_name="Series 1")
answer = ask_llm(user_question, context)
print(f"Q: {user_question}\nA: {answer}")

# Another example: race query
user_question2 = "What was the best finish time in Pair Race?"
context2 = build_rag_context(race_name="Pair Race")
answer2 = ask_llm(user_question2, context2)
print(f"\nQ: {user_question2}\nA: {answer2}")