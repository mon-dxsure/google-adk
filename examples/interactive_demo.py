#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.basic_agent import create_basic_agent
from agents.research_agent import create_research_agent
from agents.customer_service_agent import create_customer_service_system
from config.settings import settings
import json

def print_separator():
    print("\n" + "="*60 + "\n")

def display_menu():
    print_separator()
    print("Google ADK Demo - Interactive CLI")
    print(f"Test User: {settings.test_user_email}")
    print_separator()
    print("Available Agents:")
    print("1. Basic Conversational Agent")
    print("2. Research Agent (with Tools)")
    print("3. Customer Service System (Multi-Agent)")
    print("4. Configuration Info")
    print("5. Exit")
    print_separator()

def run_basic_agent():
    print("\n🤖 Basic Conversational Agent")
    print("Type 'exit' to return to menu\n")

    agent = create_basic_agent(settings.test_user_email)

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            break

        response = agent.chat(user_input)
        print(f"\nAgent: {response}\n")

def run_research_agent():
    print("\n🔬 Research Agent with Tools")
    print("Commands: 'research', 'fact-check', 'compare', 'analyze', 'exit'\n")

    agent = create_research_agent(settings.test_user_email)

    while True:
        command = input("Command: ").strip().lower()

        if command == 'exit':
            break
        elif command == 'research':
            query = input("Research query: ")
            result = agent.research(query)
            print(f"\nResult: {json.dumps(result, indent=2)}\n")
        elif command == 'fact-check':
            statement = input("Statement to fact-check: ")
            result = agent.fact_check(statement)
            print(f"\nFact Check Result: {json.dumps(result, indent=2)}\n")
        elif command == 'compare':
            options = input("Enter options (comma-separated): ").split(',')
            options = [opt.strip() for opt in options]
            criteria = input("Enter criteria (comma-separated, or press Enter for defaults): ")
            if criteria:
                criteria = [c.strip() for c in criteria.split(',')]
            else:
                criteria = None
            result = agent.compare_options(options, criteria)
            print(f"\nComparison: {json.dumps(result, indent=2)}\n")
        elif command == 'analyze':
            topic = input("Topic to analyze: ")
            depth = input("Depth (quick/standard/detailed): ").strip() or "standard"
            result = agent.analyze_topic(topic, depth)
            print(f"\nAnalysis: {json.dumps(result, indent=2)}\n")
        else:
            print("Unknown command. Try: research, fact-check, compare, analyze, or exit")

def run_customer_service():
    print("\n👥 Customer Service Multi-Agent System")
    print("Commands: 'inquiry', 'ticket', 'status', 'escalate', 'exit'\n")

    cs_system = create_customer_service_system(settings.test_user_email)

    while True:
        command = input("Command: ").strip().lower()

        if command == 'exit':
            break
        elif command == 'inquiry':
            message = input("Customer inquiry: ")
            result = cs_system.handle_inquiry(message, settings.test_user_email)
            print(f"\nResponse: {json.dumps(result, indent=2)}\n")
        elif command == 'ticket':
            issue = input("Issue description: ")
            priority = input("Priority (low/medium/high): ").strip() or "medium"
            result = cs_system.create_support_ticket(issue, settings.test_user_email, priority)
            print(f"\nTicket Created: {json.dumps(result, indent=2)}\n")
        elif command == 'status':
            result = cs_system.check_user_status(settings.test_user_email)
            print(f"\nUser Status: {json.dumps(result, indent=2)}\n")
        elif command == 'escalate':
            issue = input("Issue to escalate: ")
            reason = input("Reason for escalation: ")
            result = cs_system.escalate_issue(issue, reason, settings.test_user_email)
            print(f"\nEscalation Result: {json.dumps(result, indent=2)}\n")
        else:
            print("Unknown command. Try: inquiry, ticket, status, escalate, or exit")

def show_config():
    print("\n⚙️ Current Configuration")
    print(settings)
    auth_config = settings.get_auth_config()
    model_config = settings.get_model_config()
    user_config = settings.get_user_config()

    print("\nAuthentication Config:")
    print(json.dumps(auth_config, indent=2))
    print("\nModel Config:")
    print(json.dumps(model_config, indent=2))
    print("\nUser Config:")
    print(json.dumps(user_config, indent=2))

def main():
    print("\n🚀 Google ADK Demo Starting...")

    if not settings.validate():
        print("\n❌ Configuration Error!")
        print("Please ensure you have set up your .env file correctly.")
        print("Copy .env.example to .env and add your Google API key.")
        return

    while True:
        display_menu()
        choice = input("Select option (1-5): ").strip()

        if choice == '1':
            run_basic_agent()
        elif choice == '2':
            run_research_agent()
        elif choice == '3':
            run_customer_service()
        elif choice == '4':
            show_config()
        elif choice == '5':
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your configuration and try again.")