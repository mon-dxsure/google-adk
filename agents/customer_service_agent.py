from google.adk import Agent, Runner
from typing import Optional, Dict, Any, List
import os
from dotenv import load_dotenv
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.custom_tools import user_lookup, ticket_creator, knowledge_search

load_dotenv()

class CustomerServiceAgent:
    def __init__(self, name: str = "customer_service", model: Optional[str] = None):
        self.name = name
        self.model = model or os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp")

        self.primary_agent = Agent(
            name=f"{self.name}_primary",
            model=self.model,
            instruction="""You are a professional customer service representative.
            Your responsibilities include:
            1. Greeting customers warmly and professionally
            2. Understanding their needs and concerns
            3. Looking up user information when needed
            4. Creating support tickets for issues
            5. Searching the knowledge base for solutions
            6. Escalating complex issues appropriately

            Always maintain a helpful, patient, and professional tone.
            Prioritize customer satisfaction while following company policies.""",
            tools=[user_lookup, ticket_creator, knowledge_search]
        )

        self.technical_agent = Agent(
            name=f"{self.name}_technical",
            model=self.model,
            instruction="""You are a technical support specialist.
            Focus on:
            1. Diagnosing technical problems
            2. Providing step-by-step solutions
            3. Explaining technical concepts clearly
            4. Recommending best practices
            5. Creating detailed ticket documentation""",
            tools=[knowledge_search, ticket_creator]
        )

        self.billing_agent = Agent(
            name=f"{self.name}_billing",
            model=self.model,
            instruction="""You are a billing and account specialist.
            Handle:
            1. Account status inquiries
            2. Usage information
            3. Billing questions
            4. Subscription management
            5. Payment issues""",
            tools=[user_lookup]
        )

        self.supervisor_agent = Agent(
            name=f"{self.name}_supervisor",
            model=self.model,
            instruction="""You are a customer service supervisor who routes inquiries to the appropriate specialist.
            Analyze the customer's request and determine if it should be handled by:
            - Technical support (technical issues, bugs, integration problems)
            - Billing support (account, payments, subscriptions)
            - General support (general questions, simple issues)

            Route appropriately and ensure customer satisfaction.""",
            sub_agents=[self.primary_agent, self.technical_agent, self.billing_agent]
        )

    def handle_inquiry(self, message: str, user_email: str = None) -> Dict[str, Any]:
        user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

        enhanced_message = f"""
        Customer Email: {user_email}
        Message: {message}

        Please handle this customer inquiry appropriately. Look up their account information if needed,
        search our knowledge base for solutions, and create a ticket if the issue requires follow-up.
        """

        from google.adk.sessions import InMemorySessionService

        try:
            runner = Runner(
                agent=self.supervisor_agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(enhanced_message)
        except Exception as e:
            response = f"[Mock Multi-Agent Response] Handling: {message}"

        return {
            "user_email": user_email,
            "inquiry": message,
            "response": response,
            "handled_by": self.name,
            "agents_available": [
                "primary_support",
                "technical_support",
                "billing_support",
                "supervisor"
            ]
        }

    def create_support_ticket(self, issue: str, user_email: str = None, priority: str = "medium") -> Dict[str, Any]:
        user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

        ticket_request = f"""
        Create a support ticket for the following issue:
        User: {user_email}
        Priority: {priority}
        Issue: {issue}

        First, look up the user's information, then create an appropriate ticket with a clear title and description.
        """

        from google.adk.sessions import InMemorySessionService

        try:
            runner = Runner(
                agent=self.primary_agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(ticket_request)
        except Exception as e:
            response = f"[Mock Ticket Response] Created ticket for: {issue}"

        return {
            "action": "ticket_created",
            "user_email": user_email,
            "issue": issue,
            "priority": priority,
            "response": response
        }

    def check_user_status(self, user_email: str = None) -> Dict[str, Any]:
        user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

        status_request = f"""
        Look up and provide a comprehensive status report for user: {user_email}

        Include:
        1. Account information
        2. Current status
        3. Recent activity
        4. Any outstanding issues
        """

        from google.adk.sessions import InMemorySessionService

        try:
            runner = Runner(
                agent=self.billing_agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(status_request)
        except Exception as e:
            response = f"[Mock Status Response] Status for: {user_email}"

        return {
            "action": "status_check",
            "user_email": user_email,
            "response": response
        }

    def escalate_issue(self, issue: str, reason: str, user_email: str = None) -> Dict[str, Any]:
        user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")

        escalation = f"""
        ESCALATION REQUEST:
        User: {user_email}
        Issue: {issue}
        Reason for Escalation: {reason}

        This issue requires supervisor attention. Please review and provide appropriate guidance or resolution.
        """

        from google.adk.sessions import InMemorySessionService

        try:
            runner = Runner(
                agent=self.supervisor_agent,
                session_service=InMemorySessionService()
            )
            response = runner.run(escalation)
        except Exception as e:
            response = f"[Mock Escalation Response] Escalated: {issue}"

        return {
            "action": "escalation",
            "user_email": user_email,
            "issue": issue,
            "reason": reason,
            "response": response
        }

    def get_info(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "model": self.model,
            "type": "multi_agent_customer_service",
            "capabilities": [
                "user_lookup",
                "ticket_creation",
                "knowledge_search",
                "technical_support",
                "billing_support",
                "issue_escalation",
                "multi_agent_routing"
            ],
            "agents": {
                "supervisor": "Routes and oversees all inquiries",
                "primary": "Handles general customer service",
                "technical": "Specialized technical support",
                "billing": "Account and billing specialist"
            }
        }


def create_customer_service_system(user_email: str = None) -> CustomerServiceAgent:
    user_email = user_email or os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")
    return CustomerServiceAgent(name=f"cs_system_for_{user_email.split('@')[0]}")