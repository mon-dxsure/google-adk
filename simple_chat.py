#!/usr/bin/env python3

"""
Simple chat example with Google ADK
This demonstrates basic agent interaction without requiring user input.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.basic_agent import create_basic_agent
from config.settings import settings

def main():
    print("\n" + "="*60)
    print("  Google ADK - Simple Chat Example")
    print("="*60)

    print(f"\n📧 Test User: {settings.test_user_email}")
    print(f"🤖 Model: {settings.default_model}")

    # Create agent
    print("\n🔧 Creating agent...")
    agent = create_basic_agent(settings.test_user_email)
    print(f"✅ Agent '{agent.name}' ready!")

    # Test queries
    test_queries = [
        "What is Google ADK?",
        "How can AI agents help businesses?",
        "What are the benefits of using Gemini models?"
    ]

    print("\n💬 Testing agent responses:\n")

    for i, query in enumerate(test_queries, 1):
        print(f"{i}. Question: {query}")
        try:
            response = agent.chat(query)
            # Show first 200 chars of response
            if len(response) > 200:
                print(f"   Answer: {response[:200]}...")
            else:
                print(f"   Answer: {response}")
        except Exception as e:
            print(f"   Error: {str(e)[:100]}")
        print()

    print("="*60)
    print("\n✅ Demo complete!")
    print("\n📝 Note: This demo shows how to:")
    print("- Create a basic conversational agent")
    print("- Send queries to the agent")
    print("- Handle responses programmatically")

    print("\n🚀 For more advanced features, try:")
    print("- Research agent with tools: see agents/research_agent.py")
    print("- Multi-agent system: see agents/customer_service_agent.py")
    print("- Interactive demo: python examples/interactive_demo.py")

if __name__ == "__main__":
    if not settings.validate():
        print("\n❌ Configuration Error!")
        print("Please ensure your .env file is configured with a Google API key.")
        sys.exit(1)

    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure google-adk is installed: pip install google-adk")
        print("2. Check your API key is valid in .env")
        print("3. Verify internet connectivity")
        print(f"4. Full error: {str(e)}")