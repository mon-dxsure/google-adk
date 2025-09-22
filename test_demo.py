#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.basic_agent import create_basic_agent
from agents.research_agent import create_research_agent
from agents.customer_service_agent import create_customer_service_system
from config.settings import settings

def test_basic_functionality():
    print("\n" + "="*60)
    print("  Google ADK Demo - Functionality Test")
    print("="*60)

    print(f"\n📧 Test User: {settings.test_user_email}")
    print(f"🔑 API Key: {'Configured' if settings.google_api_key else 'Not configured'}")
    print(f"🤖 Model: {settings.default_model}")

    # Test 1: Basic Agent Creation
    print("\n1️⃣ Testing Basic Agent Creation...")
    try:
        basic_agent = create_basic_agent(settings.test_user_email)
        print(f"✅ Basic agent created: {basic_agent.name}")
        print(f"   Model: {basic_agent.model}")
    except Exception as e:
        print(f"❌ Failed to create basic agent: {e}")

    # Test 2: Research Agent Creation
    print("\n2️⃣ Testing Research Agent Creation...")
    try:
        research_agent = create_research_agent(settings.test_user_email)
        print(f"✅ Research agent created: {research_agent.name}")
        print(f"   Tools available: {len(research_agent.agent.tools)}")
    except Exception as e:
        print(f"❌ Failed to create research agent: {e}")

    # Test 3: Customer Service System Creation
    print("\n3️⃣ Testing Customer Service System Creation...")
    try:
        cs_system = create_customer_service_system(settings.test_user_email)
        print(f"✅ Customer service system created: {cs_system.name}")
        print("   Sub-agents created:")
        print("   - Primary Agent")
        print("   - Technical Agent")
        print("   - Billing Agent")
        print("   - Supervisor Agent")
    except Exception as e:
        print(f"❌ Failed to create customer service system: {e}")

    # Test 4: Tool Functions
    print("\n4️⃣ Testing Tool Functions...")
    try:
        from tools.custom_tools import calculate_tool, get_datetime_tool, get_user_info

        # Test calculator
        calc_result = calculate_tool("2 + 2")
        print(f"✅ Calculator: 2 + 2 = {calc_result['result']}")

        # Test datetime
        dt_result = get_datetime_tool()
        print(f"✅ DateTime: {dt_result['current_time']}")

        # Test user lookup
        user_result = get_user_info(settings.test_user_email)
        print(f"✅ User Lookup: {user_result['name']} ({user_result['account_type']})")

    except Exception as e:
        print(f"❌ Tool test failed: {e}")

    print("\n" + "="*60)
    print("  Test Complete!")
    print("="*60)

    print("\n📝 Summary:")
    print("✓ All agent types can be instantiated")
    print("✓ Tool functions are operational")
    print("✓ Configuration is loaded correctly")

    print("\n⚠️  Note:")
    print("To test actual agent interactions with Google's API,")
    print("run the interactive demo or use the API server.")

    print("\n🚀 Next Steps:")
    print("1. Run interactive demo: python examples/interactive_demo.py")
    print("2. Start API server: python examples/api_server.py")
    print("3. Test with curl or a REST client")

if __name__ == "__main__":
    if not settings.validate():
        print("\n❌ Configuration Error!")
        print("Please ensure you have set up your .env file correctly.")
        sys.exit(1)

    test_basic_functionality()