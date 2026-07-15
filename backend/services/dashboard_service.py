from sqlalchemy import func

from backend.database.connection import SessionLocal
from backend.database.analytics_model import AIUsageAnalytics


class DashboardService:

    def get_dashboard_metrics(self):

        db = SessionLocal()

        try:

            total_requests = db.query(
                AIUsageAnalytics
            ).count()

            cache_hits = db.query(
                AIUsageAnalytics
            ).filter(
                AIUsageAnalytics.cache_hit == True
            ).count()

            cache_miss = total_requests - cache_hits

            local_parser = db.query(
                AIUsageAnalytics
            ).filter(
                AIUsageAnalytics.parser_used == "LOCAL"
            ).count()

            gemini_parser = db.query(
                AIUsageAnalytics
            ).filter(
                AIUsageAnalytics.parser_used == "GEMINI"
            ).count()

            cache_parser = db.query(
                AIUsageAnalytics
            ).filter(
                AIUsageAnalytics.parser_used == "CACHE"
            ).count()

            avg_confidence = db.query(
                func.avg(AIUsageAnalytics.confidence)
            ).scalar()

            avg_response_time = db.query(
                func.avg(AIUsageAnalytics.response_time)
            ).scalar()

            semantic_candidates = db.query(
                func.sum(AIUsageAnalytics.semantic_candidates)
            ).scalar()

            final_candidates = db.query(
                func.sum(AIUsageAnalytics.final_candidates)
            ).scalar()

            return {

                "total_requests": total_requests,

                "cache_hits": cache_hits,

                "cache_miss": cache_miss,

                "cache_hit_rate":
                    round(
                        (cache_hits / total_requests) * 100,
                        2
                    ) if total_requests else 0,

                "local_parser": local_parser,

                "gemini_parser": gemini_parser,

                "cache_parser": cache_parser,

                "average_confidence":
                    round(avg_confidence or 0, 2),

                "average_response_time":
                    round(avg_response_time or 0, 2),

                "semantic_candidates":
                    semantic_candidates or 0,

                "final_candidates":
                    final_candidates or 0

            }

        finally:

            db.close()