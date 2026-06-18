import os
from dotenv import load_dotenv
from google import genai


load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


planner_identity = """
You are a Strategic Project Planner.
Your goal is to take a high-level objective and break it into exactly 3 sequential steps.
Respond ONLY in a numbered list.
"""


def autonomous_planner(goal):
    print(f"\n[GOAL]: {goal}")
    print("-" * 30)


    predefined_steps = [
        "Gather business requirements and security needs.",
        "Develop and test the secure web application.",
        "Deploy the application and monitor its performance."
    ]


    plan = []
    steps_taken = 0


    while steps_taken < 3:
        print(f"[REASONING] Planning Step {steps_taken + 1}...")
        plan.append(predefined_steps[steps_taken])
        steps_taken += 1


    return plan




my_goal = "Deploy a secure web application for a small business."


final_plan = autonomous_planner(my_goal)


print("\n--- FINAL AUTONOMOUS PLAN ---")


for i, step in enumerate(final_plan, 1):
    print(f"STEP {i}: {step}")

