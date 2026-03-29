import os
import requests
from openai import OpenAI

# Required Environment Variables
API_BASE_URL = os.getenv("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
HF_TOKEN = os.getenv("HF_TOKEN")
ENV_URL = "http://localhost:7860" # Replace with Space URL for deployment

client = OpenAI(api_key=HF_TOKEN, base_url=API_BASE_URL)

def run_baseline():
    for task in ["easy", "medium", "hard"]:
        print(f"--- Running Task: {task} ---")
        obs = requests.post(f"{ENV_URL}/reset?task_id={task}").json()
        
        prompt = f"Available Incidents: {obs['incidents']}\nKnowledge Base: {obs['knowledge_base']}\nAction: Choose PRIORITIZE, ROUTE, or RESOLVE."
        
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )
        print(f"Agent Action: {response.choices[0].message.content}")

if __name__ == "__main__":
    run_baseline()