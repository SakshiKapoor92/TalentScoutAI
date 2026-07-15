from datetime import datetime

from sqlalchemy import Boolean
from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String

from backend.database.connection import Base


class AIUsageAnalytics(Base):

    __tablename__ = "ai_usage_analytics"

    id = Column(Integer, primary_key=True, autoincrement=True)

    timestamp = Column(DateTime, default=datetime.utcnow)

    recruiter_prompt = Column(String)

    # Pipeline
    cache_hit = Column(Boolean, default=False)
    parser_used = Column(String)
    confidence = Column(Float, default=0)

    # Search Funnel
    semantic_candidates = Column(Integer, default=0)
    final_candidates = Column(Integer, default=0)

    # Performance
    response_time = Column(Float, default=0)

    # Token Usage
    prompt_tokens = Column(Integer, default=0)
    completion_tokens = Column(Integer, default=0)
    total_tokens = Column(Integer, default=0)

    # Cost
    estimated_cost_usd = Column(Float, default=0)
    estimated_cost_inr = Column(Float, default=0)

    # Savings
    tokens_saved = Column(Integer, default=0)
    usd_saved = Column(Float, default=0)
    inr_saved = Column(Float, default=0)

    # AI Optimization
    gemini_call_avoided = Column(Boolean, default=False)