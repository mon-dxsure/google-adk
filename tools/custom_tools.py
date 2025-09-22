from google.adk.tools import FunctionTool
from typing import Dict, Any, List, Optional
import datetime
import random
import math

def calculate_tool(expression: str) -> Dict[str, Any]:
    """
    Calculate a mathematical expression.

    Args:
        expression: A mathematical expression to evaluate

    Returns:
        The result of the calculation
    """
    try:
        result = eval(expression, {"__builtins__": {}},
                     {"math": math, "abs": abs, "round": round,
                      "min": min, "max": max, "sum": sum})
        return {"result": result, "expression": expression}
    except Exception as e:
        return {"error": str(e), "expression": expression}

def get_datetime_tool() -> Dict[str, Any]:
    """
    Get current date and time information.

    Returns:
        Current datetime information
    """
    now = datetime.datetime.now()
    return {
        "current_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "day_of_week": now.strftime("%A"),
        "timestamp": now.timestamp()
    }

def search_knowledge_base(query: str, category: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Search a mock knowledge base for information.

    Args:
        query: Search query
        category: Optional category filter

    Returns:
        List of relevant results
    """
    mock_kb = [
        {
            "id": "kb001",
            "title": "Google ADK Overview",
            "category": "documentation",
            "content": "Google Agent Development Kit (ADK) is an open-source framework for building AI agents.",
            "relevance": 0.95
        },
        {
            "id": "kb002",
            "title": "Setting up Authentication",
            "category": "setup",
            "content": "To authenticate with Google ADK, you can use API keys from Google AI Studio or Vertex AI credentials.",
            "relevance": 0.88
        },
        {
            "id": "kb003",
            "title": "Creating Your First Agent",
            "category": "tutorial",
            "content": "Start by importing the Agent class and defining your agent's instructions and tools.",
            "relevance": 0.92
        },
        {
            "id": "kb004",
            "title": "Multi-Agent Systems",
            "category": "advanced",
            "content": "ADK supports creating hierarchical multi-agent systems where agents can delegate to sub-agents.",
            "relevance": 0.85
        },
        {
            "id": "kb005",
            "title": "Tool Integration",
            "category": "features",
            "content": "Agents can use tools for web search, calculations, API calls, and custom functions.",
            "relevance": 0.90
        }
    ]

    results = []
    query_lower = query.lower()

    for item in mock_kb:
        if category and item["category"] != category:
            continue

        if (query_lower in item["title"].lower() or
            query_lower in item["content"].lower()):
            results.append(item)

    results.sort(key=lambda x: x["relevance"], reverse=True)
    return results[:3]

def get_user_info(email: str) -> Dict[str, Any]:
    """
    Get mock user information for demo purposes.

    Args:
        email: User email address

    Returns:
        User information
    """
    if email == "mondweep@brigade-halo.com":
        return {
            "email": email,
            "name": "Test User",
            "account_type": "enterprise",
            "status": "active",
            "preferences": {
                "language": "en",
                "timezone": "UTC",
                "notifications": True
            },
            "usage": {
                "api_calls_today": random.randint(10, 100),
                "agents_created": 3,
                "last_active": datetime.datetime.now().isoformat()
            }
        }
    else:
        return {
            "email": email,
            "name": "Guest User",
            "account_type": "free",
            "status": "active"
        }

def create_ticket(title: str, description: str, priority: str = "medium", user_email: Optional[str] = None) -> Dict[str, Any]:
    """
    Create a support ticket.

    Args:
        title: Ticket title
        description: Detailed description
        priority: Ticket priority (low, medium, high)
        user_email: User's email address

    Returns:
        Ticket information
    """
    ticket_id = f"TKT-{random.randint(10000, 99999)}"
    return {
        "ticket_id": ticket_id,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "open",
        "created_at": datetime.datetime.now().isoformat(),
        "user_email": user_email or "mondweep@brigade-halo.com",
        "assigned_to": "support_team"
    }

calculator = FunctionTool(calculate_tool)
datetime_info = FunctionTool(get_datetime_tool)
knowledge_search = FunctionTool(search_knowledge_base)
user_lookup = FunctionTool(get_user_info)
ticket_creator = FunctionTool(create_ticket)

ALL_TOOLS = [calculator, datetime_info, knowledge_search, user_lookup, ticket_creator]