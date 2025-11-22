# ag.py
from dotenv import load_dotenv
from agents import Agent,  function_tool

load_dotenv()

# Define a tool
@function_tool
def look_up_order(order_id: str) -> str:
    return f"Order {order_id} is currently in transit."

# 1. Create the Main Agent
triage_agent = Agent(
    name="Triage Agent",
    instructions="You are a helpful WhatsApp assistant. Greet the user and find out what they need. If they ask about an order, use the lookup tool.",
    model="gpt-4.1-mini", # FIXED TYPO: not '4o' It is '4.1'
    tools=[look_up_order],
)

