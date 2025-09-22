#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import uvicorn

from agents.basic_agent import create_basic_agent
from agents.research_agent import create_research_agent
from agents.customer_service_agent import create_customer_service_system
from config.settings import settings

app = FastAPI(
    title="Google ADK Demo API",
    description="API server for Google Agent Development Kit demonstration",
    version="0.1.0"
)

class ChatRequest(BaseModel):
    message: str
    context: Optional[Dict[str, Any]] = None
    user_email: Optional[str] = None

class ResearchRequest(BaseModel):
    query: str
    depth: Optional[str] = "standard"
    user_email: Optional[str] = None

class FactCheckRequest(BaseModel):
    statement: str
    user_email: Optional[str] = None

class CompareRequest(BaseModel):
    options: List[str]
    criteria: Optional[List[str]] = None
    user_email: Optional[str] = None

class CustomerInquiryRequest(BaseModel):
    message: str
    user_email: Optional[str] = None

class TicketRequest(BaseModel):
    issue: str
    priority: Optional[str] = "medium"
    user_email: Optional[str] = None

class EscalationRequest(BaseModel):
    issue: str
    reason: str
    user_email: Optional[str] = None

@app.get("/")
async def root():
    return {
        "service": "Google ADK Demo API",
        "status": "running",
        "test_user": settings.test_user_email,
        "endpoints": {
            "chat": "/chat",
            "research": "/research/*",
            "customer_service": "/customer-service/*",
            "config": "/config"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "configured": settings.validate()}

@app.get("/config")
async def get_config():
    return {
        "model": settings.default_model,
        "test_user": settings.test_user_email,
        "auth_configured": bool(settings.google_api_key or settings.google_cloud_project),
        "server": f"{settings.server_host}:{settings.server_port}"
    }

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        agent = create_basic_agent(user_email)
        response = agent.chat(request.message, request.context)
        return {
            "user_email": user_email,
            "message": request.message,
            "response": response
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/research/query")
async def research_query(request: ResearchRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        researcher = create_research_agent(user_email)
        result = researcher.analyze_topic(request.query, request.depth)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/research/fact-check")
async def fact_check(request: FactCheckRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        researcher = create_research_agent(user_email)
        result = researcher.fact_check(request.statement)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/research/compare")
async def compare_options(request: CompareRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        researcher = create_research_agent(user_email)
        result = researcher.compare_options(request.options, request.criteria)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/customer-service/inquiry")
async def handle_inquiry(request: CustomerInquiryRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        cs_system = create_customer_service_system(user_email)
        result = cs_system.handle_inquiry(request.message, user_email)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/customer-service/ticket")
async def create_ticket(request: TicketRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        cs_system = create_customer_service_system(user_email)
        result = cs_system.create_support_ticket(
            request.issue,
            user_email,
            request.priority
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/customer-service/status/{email}")
async def check_status(email: str):
    try:
        cs_system = create_customer_service_system(email)
        result = cs_system.check_user_status(email)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/customer-service/escalate")
async def escalate_issue(request: EscalationRequest):
    try:
        user_email = request.user_email or settings.test_user_email
        cs_system = create_customer_service_system(user_email)
        result = cs_system.escalate_issue(
            request.issue,
            request.reason,
            user_email
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc),
            "type": type(exc).__name__,
            "path": request.url.path
        }
    )

def main():
    print("\n🚀 Starting Google ADK Demo API Server")
    print(f"📧 Test User: {settings.test_user_email}")
    print(f"🔧 Model: {settings.default_model}")

    if not settings.validate():
        print("\n❌ Configuration Error!")
        print("Please ensure you have set up your .env file correctly.")
        print("Copy .env.example to .env and add your Google API key.")
        return

    print(f"\n✅ Server starting at http://{settings.server_host}:{settings.server_port}")
    print("📖 API Documentation: http://localhost:8000/docs")
    print("🔄 Interactive API: http://localhost:8000/redoc")
    print("\nPress Ctrl+C to stop the server")

    uvicorn.run(
        app,
        host=settings.server_host,
        port=settings.server_port,
        log_level=settings.log_level.lower()
    )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")