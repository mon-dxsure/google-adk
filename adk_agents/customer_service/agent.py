from google.adk import Agent
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from tools.custom_tools import user_lookup, ticket_creator, knowledge_search

# Customer Service Multi-Agent System
primary_agent = Agent(
    name="primary_support",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp"),
    instruction="""You are a professional customer service representative.

    Responsibilities:
    - Greet customers warmly and professionally
    - Understand their needs and concerns
    - Look up user information when needed
    - Create support tickets for issues
    - Search knowledge base for solutions

    Always maintain a helpful, patient, and professional tone.
    Test user: mondweep@brigade-halo.com""",
    tools=[user_lookup, ticket_creator, knowledge_search],
)

technical_agent = Agent(
    name="technical_support",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp"),
    instruction="""You are a technical support specialist.

    Focus on:
    - Diagnosing technical problems
    - Providing step-by-step solutions
    - Explaining technical concepts clearly
    - Recommending best practices
    - Creating detailed ticket documentation

    Test user: mondweep@brigade-halo.com""",
    tools=[knowledge_search, ticket_creator],
)

billing_agent = Agent(
    name="billing_support",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp"),
    instruction="""You are a billing and account specialist.

    Handle:
    - Account status inquiries
    - Usage information
    - Billing questions
    - Subscription management
    - Payment issues

    Test user: mondweep@brigade-halo.com""",
    tools=[user_lookup],
)

# Main supervisor agent that orchestrates the team
root_agent = Agent(
    name="customer_service_supervisor",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp"),
    instruction="""You are a customer service supervisor who routes inquiries to appropriate specialists.

    Analyze customer requests and determine routing:
    - Technical support: bugs, integration problems, technical issues
    - Billing support: accounts, payments, subscriptions
    - Primary support: general questions, simple issues

    Ensure customer satisfaction and proper issue resolution.
    Test user: mondweep@brigade-halo.com""",
    sub_agents=[primary_agent, technical_agent, billing_agent],
)