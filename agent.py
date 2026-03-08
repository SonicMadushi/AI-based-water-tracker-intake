import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

# 1. Load environment variables from the .env file in the root folder
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize the LLM
# Note: Ensure your API key is valid in your .env file
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    openai_api_key=OPENAI_API_KEY
)

class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
        # We've enhanced the prompt to ask for a structured response
        prompt = f"""
        The user has consumed {intake_ml} ml of water today.
        
        Please provide:
        1. An analysis of whether this is sufficient (assuming average adult stats).
        2. Specific recommendations to improve hydration.
        3. A brief mention of how factors like age and climate change this need.
        """

        # Using invoke to get the response from the model
        response = llm.invoke([HumanMessage(content=prompt)])
        return response.content


if __name__ == "__main__":
    # Initialize the agent
    agent = WaterIntakeAgent()

    # Define the test intake
    intake_ml = 1500
    
    print(f"--- Starting Analysis ---")
    print(f"Sending {intake_ml}ml data to OpenAI...")

    try:
        # Call the analysis method
        analysis = agent.analyze_intake(intake_ml)

        # Print the final result to the terminal
        print("\n--- AI ANALYSIS REPORT ---")
        print(analysis)
        print("\n--------------------------")
        
    except Exception as e:
        print(f"\n[ERROR]: Something went wrong. Check your API key or internet connection.")
        print(f"Details: {e}")