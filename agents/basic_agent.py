from google.adk import Agent
from typing import Optional, Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

class BasicAgent:
    def __init__(self, name: str = "assistant", model: Optional[str] = None):
        self.name = name
        self.model = model or os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp")

        self.agent = Agent(
            name=self.name,
            model=self.model,
            instruction="""You are a helpful AI assistant.
            Provide clear, accurate, and friendly responses to user queries.
            Be concise but thorough in your explanations."""
        )

    def chat(self, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        from google.adk import Runner
        from google.adk.sessions import InMemorySessionService

        if context:
            message = f"Context: {context}\n\nUser: {message}"

        try:
            runner = Runner(
                agent=self.agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(message)
            return str(response)
        except Exception as e:
            # Fallback for testing without actual API
            return f"[Mock Response] I would respond to: {message}"

    def get_info(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "model": self.model,
            "type": "basic_conversational",
            "capabilities": ["general_conversation", "question_answering"]
        }


def create_basic_agent(user_email: str = None) -> BasicAgent:
    user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

    agent = BasicAgent(name=f"assistant_for_{user_email.split('@')[0]}")
    return agent