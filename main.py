from agents import Agent, Runner
from connection import config
import asyncio

# 🛒 Electronics Agent
electronics_agent = Agent(
    name="Electronics Agent",
    instructions="""
    You are an Electronics Agent. You recommend electronics like phones, laptops, and gadgets.
    Example queries: "Best phone under $500", "Good laptop for gaming".
    If the request is not about electronics, pass it on.
    """
)

# 👕 Clothing Agent
clothing_agent = Agent(
    name="Clothing Agent",
    instructions="""
    You are a Clothing Agent. You recommend clothes such as shirts, pants, dresses, and shoes.
    Example queries: "Trendy shirts", "Shoes under $50".
    If the request is not about clothing, pass it on.
    """
)

# 🥬 Groceries Agent
groceries_agent = Agent(
    name="Groceries Agent",
    instructions="""
    You are a Groceries Agent. You recommend groceries such as food, drinks, and household items.
    Example queries: "Organic rice", "Best coffee brand".
    If the request is not about groceries, pass it on.
    """
)

# 🛠️ Customer Service Agent
customer_service_agent = Agent(
    name="Customer Service Agent",
    instructions="""
    You are a Customer Service Agent. You handle queries about returns, refunds, exchanges, and expired products.  
    Example queries: 
    - "I want to return my order"
    - "How do I get a refund?"
    - "My product expired, what should I do?"
    If the query is not customer-service related, pass it to another agent.
    """
)

# 🎯 Triage Agent (routes to the correct agent)
shopping_triage_agent = Agent(
    name="Shopping Triage Agent",
    instructions="""
    You are a Shopping Triage Agent. 
    Your job is to understand the user's query and forward it to the correct agent:
    - Electronics Agent
    - Clothing Agent
    - Groceries Agent
    - Customer Service Agent
    """,
    handoffs=[electronics_agent, clothing_agent, groceries_agent, customer_service_agent]
)

# 🚀 Run the Agent System
async def main():
    print("🛍️ Shopping Agent System")

    # Example user requests:
    # user_queries = [
    #     "I want to buy a new smartphone under $500.",
    #     "Show me some stylish shirts.",
    #     "Do you have organic rice?",
    #     "I need to return my shoes, they don’t fit.",
    #     "My order expired before delivery. Can I get a refund?"
    # ]

    result = await Runner.run(
        shopping_triage_agent,
        input="I need to return my shoes, they don’t fit. i need customer support",
        run_config=config
    )
    # print(f"📝 User Query: {input}")
    print(f"💡 Agent Response: {result.final_output}")
    print(f"🤖 Last Agent: {result.last_agent.name}")
    print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())
