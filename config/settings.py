import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

class Settings:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent

        self.google_api_key = os.getenv("GOOGLE_API_KEY")
        self.google_cloud_project = os.getenv("GOOGLE_CLOUD_PROJECT")
        self.google_cloud_region = os.getenv("GOOGLE_CLOUD_REGION", "us-central1")
        self.google_application_credentials = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

        self.default_model = os.getenv("DEFAULT_MODEL", "gemini-2.0-flash-exp")
        self.default_temperature = float(os.getenv("DEFAULT_TEMPERATURE", "0.7"))
        self.max_tokens = int(os.getenv("MAX_TOKENS", "8192"))

        self.test_user_email = os.getenv("TEST_USER_EMAIL", "mondweep@brigade-halo.com")
        self.test_user_name = os.getenv("TEST_USER_NAME", "Test User")
        self.test_user_role = os.getenv("TEST_USER_ROLE", "customer")

        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.debug_mode = os.getenv("DEBUG_MODE", "false").lower() == "true"

        self.server_host = os.getenv("SERVER_HOST", "0.0.0.0")
        self.server_port = int(os.getenv("SERVER_PORT", "8000"))

    def get_auth_config(self) -> Dict[str, Any]:
        if self.google_api_key:
            return {
                "auth_type": "api_key",
                "api_key": self.google_api_key
            }
        elif self.google_cloud_project:
            return {
                "auth_type": "vertex_ai",
                "project": self.google_cloud_project,
                "region": self.google_cloud_region,
                "credentials": self.google_application_credentials
            }
        else:
            raise ValueError("No authentication method configured. Please set GOOGLE_API_KEY or GOOGLE_CLOUD_PROJECT")

    def get_model_config(self) -> Dict[str, Any]:
        return {
            "model": self.default_model,
            "temperature": self.default_temperature,
            "max_tokens": self.max_tokens
        }

    def get_user_config(self) -> Dict[str, Any]:
        return {
            "email": self.test_user_email,
            "name": self.test_user_name,
            "role": self.test_user_role
        }

    def validate(self) -> bool:
        if not (self.google_api_key or self.google_cloud_project):
            print("Warning: No authentication configured")
            return False

        if not self.test_user_email:
            print("Warning: No test user email configured")
            return False

        return True

    def __str__(self) -> str:
        auth_type = "API Key" if self.google_api_key else "Vertex AI" if self.google_cloud_project else "None"
        return f"""
Google ADK Configuration:
- Authentication: {auth_type}
- Model: {self.default_model}
- Temperature: {self.default_temperature}
- Max Tokens: {self.max_tokens}
- Test User: {self.test_user_email}
- Debug Mode: {self.debug_mode}
- Server: {self.server_host}:{self.server_port}
"""

settings = Settings()