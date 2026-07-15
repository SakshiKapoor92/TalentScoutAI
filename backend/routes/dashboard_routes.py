from fastapi import APIRouter

from sqlalchemy import func

from backend.database.connection import SessionLocal
from backend.database.analytics_model import AIUsageAnalytics

router = APIRouter(
    prefix="/api/v1/dashboard",
    tags=["Dashboard"]
)


@router.get("/analytics")
def analytics():

    db = SessionLocal()

    try:

        total_requests = db.query(AIUsageAnalytics).count()

        if total_requests == 0:

            return {
                "total_requests": 0,
                "cache_hits": 0,
                "cache_hit_rate": 0,
                "local_parser": 0,
                "gemini_parser": 0,
                "cache_parser": 0,
                "gemini_calls_avoided": 0,
                "tokens_saved": 0,
                "usd_saved": 0,
                "inr_saved": 0,
                "avg_semantic_candidates": 0,
                "avg_final_candidates": 0,
                "average_confidence": 0,
                "average_response_time": 0
            }

        cache_hits = db.query(AIUsageAnalytics).filter(
            AIUsageAnalytics.cache_hit == True
        ).count()

        local_parser = db.query(AIUsageAnalytics).filter(
            AIUsageAnalytics.parser_used == "LOCAL"
        ).count()

        gemini_parser = db.query(AIUsageAnalytics).filter(
            AIUsageAnalytics.parser_used == "GEMINI"
        ).count()

        cache_parser = db.query(AIUsageAnalytics).filter(
            AIUsageAnalytics.parser_used == "CACHE"
        ).count()

        gemini_calls_avoided = db.query(AIUsageAnalytics).filter(
            AIUsageAnalytics.gemini_call_avoided == True
        ).count()

        tokens_saved = db.query(
            func.sum(AIUsageAnalytics.tokens_saved)
        ).scalar() or 0

        usd_saved = db.query(
            func.sum(AIUsageAnalytics.usd_saved)
        ).scalar() or 0

        inr_saved = db.query(
            func.sum(AIUsageAnalytics.inr_saved)
        ).scalar() or 0

        avg_semantic = db.query(
            func.avg(AIUsageAnalytics.semantic_candidates)
        ).scalar() or 0

        avg_final = db.query(
            func.avg(AIUsageAnalytics.final_candidates)
        ).scalar() or 0

        avg_confidence = db.query(
            func.avg(AIUsageAnalytics.confidence)
        ).scalar() or 0

        avg_response = db.query(
            func.avg(AIUsageAnalytics.response_time)
        ).scalar() or 0

        return {

            "total_requests": total_requests,

            "cache_hits": cache_hits,

            "cache_hit_rate": round(
                cache_hits * 100 / total_requests, 2
            ),

            "local_parser": local_parser,

            "gemini_parser": gemini_parser,

            "cache_parser": cache_parser,

            "gemini_calls_avoided": gemini_calls_avoided,

            "tokens_saved": int(tokens_saved),

            "usd_saved": round(usd_saved, 6),

            "inr_saved": round(inr_saved, 2),

            "avg_semantic_candidates": round(avg_semantic, 2),

            "avg_final_candidates": round(avg_final, 2),

            "average_confidence": round(avg_confidence, 2),

            "average_response_time": round(avg_response, 2)

        }

    finally:

        db.close()