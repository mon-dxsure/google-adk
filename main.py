#!/usr/bin/env python3

import sys
from config.settings import settings

def main():
    print("\n" + "="*60)
    print("  Google Agent Development Kit (ADK) Demo")
    print("="*60)

    print(f"\n📧 Test User: {settings.test_user_email}")
    print(f"🔑 API Key: {'Configured' if settings.google_api_key else 'Not configured'}")
    print(f"🤖 Model: {settings.default_model}")

    print("\n📚 Available Demos:")
    print("\n1. Interactive CLI Demo:")
    print("   python examples/interactive_demo.py")

    print("\n2. API Server:")
    print("   python examples/api_server.py")

    print("\n3. Quick Test:")
    print("   python examples/quick_test.py")

    print("\n📖 Documentation:")
    print("   See README.md for detailed usage instructions")

    print("\n⚠️  Important Notes:")
    print("1. The actual google-adk package needs to be installed:")
    print("   pip install google-adk")
    print("\n2. This demo uses mock implementations for demonstration")
    print("   In production, it will connect to Google's services")

    print("\n" + "="*60)

    if not settings.validate():
        print("\n❌ Configuration Warning:")
        print("   Your .env file needs to be configured with a Google API key")
        print("   Copy .env.example to .env and add your credentials")

if __name__ == "__main__":
    main()