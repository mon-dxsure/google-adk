from google.adk import Agent, Runner
from typing import Optional, Dict, Any, List
import os
from dotenv import load_dotenv
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.custom_tools import ALL_TOOLS

load_dotenv()

class ResearchAgent:
    def __init__(self, name: str = "research_assistant", model: Optional[str] = None):
        self.name = name
        self.model = model or os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp")

        self.agent = Agent(
            name=self.name,
            model=self.model,
            instruction="""You are a knowledgeable research assistant with access to various tools.
            Your role is to help users find information, perform calculations, and provide detailed answers.

            When answering questions:
            1. Use the knowledge_search tool to find relevant information
            2. Use the calculator for mathematical computations
            3. Use datetime_info for time-related queries
            4. Provide comprehensive, well-structured responses
            5. Cite your sources when using the knowledge base

            Always be thorough and accurate in your research.""",
            tools=ALL_TOOLS
        )

    def research(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        from google.adk.sessions import InMemorySessionService

        if context:
            query = f"Context: {context}\n\nResearch Query: {query}"

        try:
            runner = Runner(
                agent=self.agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(query)
        except Exception as e:
            response = f"[Mock Response with tools] Research on: {query}"

        return {
            "query": query,
            "response": response,
            "agent": self.name,
            "tools_available": [tool.name for tool in ALL_TOOLS]
        }

    def analyze_topic(self, topic: str, depth: str = "standard") -> Dict[str, Any]:
        depth_instructions = {
            "quick": "Provide a brief overview in 2-3 sentences.",
            "standard": "Provide a comprehensive analysis with key points.",
            "detailed": "Provide an in-depth analysis with examples and implications."
        }

        instruction = depth_instructions.get(depth, depth_instructions["standard"])

        query = f"""Analyze the following topic: {topic}

        {instruction}

        Use available tools to gather information and provide calculations if relevant."""

        return self.research(query)

    def compare_options(self, options: List[str], criteria: List[str] = None) -> Dict[str, Any]:
        if not criteria:
            criteria = ["advantages", "disadvantages", "use cases"]

        query = f"""Compare the following options: {', '.join(options)}

        Evaluation criteria: {', '.join(criteria)}

        Provide a structured comparison with recommendations."""

        return self.research(query)

    def fact_check(self, statement: str) -> Dict[str, Any]:
        query = f"""Fact-check the following statement: "{statement}"

        1. Search for relevant information
        2. Verify the accuracy
        3. Provide supporting or contradicting evidence
        4. Give a verdict: True, False, or Partially True with explanation"""

        return self.research(query)

    def get_info(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "model": self.model,
            "type": "research_assistant",
            "capabilities": [
                "information_retrieval",
                "calculations",
                "fact_checking",
                "comparative_analysis",
                "topic_research"
            ],
            "tools": [tool.name for tool in ALL_TOOLS]
        }


def create_research_agent(user_email: str = None) -> ResearchAgent:
    user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

    agent = ResearchAgent(name=f"researcher_for_{user_email.split('@')[0]}")
    return agent