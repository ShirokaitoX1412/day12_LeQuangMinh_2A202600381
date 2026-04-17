"""
Pydantic Models - Request/Response Validation

Provides type-safe request/response models with validation.
"""
from pydantic import BaseModel, Field
from typing import Optional


class AskRequest(BaseModel):
    """Request model for asking questions."""
    question: str = Field(
        ..., 
        min_length=1, 
        max_length=2000,
        description="Your question for the AI agent"
    )
    model: Optional[str] = Field(
        default="gpt-4o-mini",
        description="LLM model to use"
    )


class AskResponse(BaseModel):
    """Response model for agent answers."""
    question: str
    answer: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    timestamp: str


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    environment: str
    uptime_seconds: float
    total_requests: int
    checks: dict
    timestamp: str


class ReadyResponse(BaseModel):
    """Readiness check response."""
    ready: bool
    in_flight_requests: int


class ErrorResponse(BaseModel):
    """Error response model."""
    error: str
    detail: Optional[str] = None
    status_code: int


class UsageResponse(BaseModel):
    """Usage statistics response."""
    user_id: str
    date: str
    requests: int
    input_tokens: int
    output_tokens: int
    cost_usd: float
    budget_usd: float
    budget_remaining_usd: float
    budget_used_pct: float


class TokenResponse(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str
    expires_in_minutes: int
    hint: str


class LoginRequest(BaseModel):
    """Login request model."""
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=100)