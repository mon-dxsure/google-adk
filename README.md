# Google Agent Development Kit (ADK) - Demo Implementation

A comprehensive demonstration of Google's Agent Development Kit featuring multiple agent types, tools integration, and multi-agent orchestration.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Google AI Studio API Key or Vertex AI credentials

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/google-adk.git
cd google-adk
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure authentication:
```bash
cp .env.example .env
# Edit .env and add your Google API key
```

### Test User Configuration
The demo is configured for testing with: `mondweep@brigade-halo.com`

## 📁 Project Structure

```
google-adk/
├── agents/                 # Agent implementations
│   ├── basic_agent.py     # Simple conversational agent
│   ├── research_agent.py  # Tool-enabled research assistant
│   └── customer_service_agent.py  # Multi-agent customer service system
├── tools/                  # Custom tools and functions
│   └── custom_tools.py    # Calculator, search, user lookup, etc.
├── examples/              # Usage examples and demos
├── tests/                 # Test suites
├── config/                # Configuration management
│   └── settings.py       # Central settings management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🤖 Available Agents

### 1. Basic Conversational Agent
Simple chat agent for general conversations and Q&A.

```python
from agents.basic_agent import create_basic_agent

agent = create_basic_agent("mondweep@brigade-halo.com")
response = agent.chat("What is Google ADK?")
print(response)
```

### 2. Research Agent
Advanced agent with tools for calculations, knowledge search, and fact-checking.

```python
from agents.research_agent import create_research_agent

researcher = create_research_agent("mondweep@brigade-halo.com")

# Research a topic
result = researcher.research("Explain machine learning")

# Fact-check a statement
fact_check = researcher.fact_check("Python was created in 1991")

# Compare options
comparison = researcher.compare_options(
    ["Python", "JavaScript", "Go"],
    ["performance", "ease of learning", "ecosystem"]
)
```

### 3. Customer Service Multi-Agent System
Hierarchical system with specialized sub-agents for different support areas.

```python
from agents.customer_service_agent import create_customer_service_system

cs_system = create_customer_service_system("mondweep@brigade-halo.com")

# Handle customer inquiry
response = cs_system.handle_inquiry(
    "I'm having trouble with my API quota",
    "mondweep@brigade-halo.com"
)

# Create support ticket
ticket = cs_system.create_support_ticket(
    "API returns 429 error",
    "mondweep@brigade-halo.com",
    priority="high"
)

# Check user status
status = cs_system.check_user_status("mondweep@brigade-halo.com")
```

## 🛠️ Available Tools

- **Calculator**: Mathematical computations
- **DateTime Info**: Current date/time information
- **Knowledge Search**: Search internal knowledge base
- **User Lookup**: Retrieve user account information
- **Ticket Creator**: Create support tickets

## 🏃 Running the Demo

### Interactive CLI Mode
```bash
python examples/interactive_demo.py
```

### API Server Mode
```bash
python examples/api_server.py
# Server runs on http://localhost:8000
```

### Quick Test Script
```bash
python examples/quick_test.py
```

## 🔧 Configuration

### Environment Variables
- `GOOGLE_API_KEY`: Your Google AI Studio API key
- `DEFAULT_MODEL`: Model to use (default: gemini-2.0-flash-exp)
- `DEFAULT_TEMPERATURE`: Model temperature (default: 0.7)
- `MAX_TOKENS`: Maximum response tokens (default: 8192)
- `TEST_USER_EMAIL`: Test user email (default: mondweep@brigade-halo.com)

### Authentication Options

#### Option 1: Google AI Studio (Recommended)
1. Get API key from [aistudio.google.com](https://aistudio.google.com)
2. Set `GOOGLE_API_KEY` in `.env`

#### Option 2: Vertex AI
1. Set up Google Cloud project
2. Configure credentials:
```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"
export GOOGLE_APPLICATION_CREDENTIALS="path/to/service-account.json"
```

## 📊 Testing

Run the test suite:
```bash
pytest tests/
```

Run specific test:
```bash
pytest tests/test_basic_agent.py
```

## 🎯 Use Cases

1. **Customer Support Automation**: Multi-agent system handles inquiries, creates tickets, and escalates issues
2. **Research Assistant**: Fact-checking, information retrieval, and comparative analysis
3. **Interactive Chatbot**: General conversation and Q&A
4. **Tool Integration**: Demonstrate custom tool creation and integration

## 📚 Documentation

- [Google ADK Official Docs](https://github.com/google/adk-python)
- [Gemini API Documentation](https://ai.google.dev/docs)
- [Vertex AI Documentation](https://cloud.google.com/vertex-ai/docs)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Google ADK Team for the excellent framework
- Google AI Studio for accessible API access
- Community contributors and testers

## 📞 Support

For issues or questions:
- Create an issue in the repository
- Contact: mondweep@brigade-halo.com (test user)

---

**Note**: This is a demonstration project. For production use, please implement proper security, error handling, and authentication mechanisms.