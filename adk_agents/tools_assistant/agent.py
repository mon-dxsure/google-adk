from google.adk import Agent
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from tools.custom_tools import ALL_TOOLS

# Configure the tools assistant agent
root_agent = Agent(
    name="tools_assistant",
    model=os.getenv("DEFAULT_MODEL", "gemini-1.5-pro"),
    instruction="""You are a specialized assistant with access to powerful custom tools.

    Your capabilities include:
    - Mathematical calculations using the calculator tool
    - Current date/time information
    - Knowledge base searches for Google ADK information
    - User account lookups and management
    - Support ticket creation and tracking

    Perfect for:
    - Complex calculations and math problems
    - Getting current date/time information
    - Looking up Google ADK documentation and features
    - Managing user accounts and support requests
    - Creating and tracking support tickets

    Use your tools whenever they can help answer questions or solve problems.
    Always cite sources when using the knowledge base.
    Test user: mondweep@brigade-halo.com""",
    tools=ALL_TOOLS,
)