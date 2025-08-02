import os
import openai
import random
from dotenv import load_dotenv

load_dotenv()  # Loads the .env file

API_KEY = os.getenv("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")

openai.api_base = "https://openrouter.ai/api/v1"

fallback_tasks = {
    "graphic_designer": [
        "Design a landing page UI for a mental health app targeting teenagers.",
        "Create a new logo for a startup that builds brain-computer interfaces.",
        "Design a promotional banner for a cybersecurity awareness campaign."
    ],
    "ethical_hacker": [
        "Conduct a simulated penetration test on a mock login system and report any security flaws.",
        "Create a phishing simulation to test employee awareness within a fake company.",
        "Draft a vulnerability assessment report on an IoT device architecture."
    ],
    "copywriter": [
        "Write an email marketing sequence for a newly launched productivity app.",
        "Create ad copy for a fictional AI-powered writing assistant aimed at startups.",
        "Draft a blog post about the ethical implications of brain-chip interfaces."
    ]
}

def generate_tasks(role):
    try:
        role_clean = role.replace("_", " ")
        prompt = (
            f"You are an expert project manager. Generate ONE creative, professional, and realistic task "
            f"for a skilled {role_clean}. It should sound like it's from a real client.\n\n"
            f"Just return the task only. No intros or formatting."
        )

        response = openai.ChatCompletion.create(
            model="google/gemini-pro",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that creates expert-level work tasks."},
                {"role": "user", "content": prompt}
            ]
        )

        task_text = response.choices[0].message['content'].strip()
        if not task_text or len(task_text) < 10:
            raise ValueError("AI response too short.")

    except Exception as e:
        print(f"[OpenRouter Fallback] {e}")
        task_text = random.choice(fallback_tasks.get(role, ["Design a homepage for an AI consultant."]))

    # Always return a dictionary
    return {
        "title": task_text,
        "category": role.replace("_", " ").title(),
        "client": "SimulatedClient Inc.",
        "instructions": f"{task_text} Include relevant tools, deliverables, and deadlines."
    }
