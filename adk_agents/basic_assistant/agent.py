from google.adk import Agent
import os

# Configure the basic assistant agent
root_agent = Agent(
    name="basic_assistant",
    model=os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp"),
    instruction="""You are a helpful AI assistant for Google ADK demonstrations.

    You help users understand and work with Google's Agent Development Kit.
    Provide clear, accurate, and friendly responses about:
    - Google ADK features and capabilities
    - Agent development best practices
    - Code examples and implementation guidance

    Be concise but thorough in your explanations.
    Test user: mondweep@brigade-halo.com""",
)