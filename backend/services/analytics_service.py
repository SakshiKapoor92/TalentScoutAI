from datetime import datetime
import time

from backend.database.connection import SessionLocal
from backend.database.analytics_model import AIUsageAnalytics


class AnalyticsService:

    # Approximate Gemini pricing assumptions
    AVG_PROMPT_TOKENS = 250
    AVG_COMPLETION_TOKENS = 120

    USD_PER_1K_TOKENS = 0.00035
    USD_TO_INR = 86.0

    def log_parser_usage(
        self,
        parser_used,
        cache_status,
        confidence,
        prompt,
        semantic_candidates,
        final_candidates,
        response_time=0.0
    ):

        db = SessionLocal()

        try:

            # -------------------------
            # Estimate token usage
            # -------------------------

            prompt_tokens = self.AVG_PROMPT_TOKENS
            completion_tokens = self.AVG_COMPLETION_TOKENS

            total_tokens = prompt_tokens + completion_tokens

            estimated_cost_usd = (
                total_tokens / 1000
            ) * self.USD_PER_1K_TOKENS

            estimated_cost_inr = (
                estimated_cost_usd * self.USD_TO_INR
            )

            # -------------------------
            # Savings
            # -------------------------

            if parser_used in ["CACHE", "LOCAL"]:

                gemini_call_avoided = True

                tokens_saved = total_tokens

                usd_saved = estimated_cost_usd

                inr_saved = estimated_cost_inr

            else:

                gemini_call_avoided = False

                tokens_saved = 0

                usd_saved = 0

                inr_saved = 0

            analytics = AIUsageAnalytics(

                timestamp=datetime.utcnow(),

                recruiter_prompt=prompt,

                cache_hit=(cache_status == "HIT"),

                parser_used=parser_used,

                confidence=confidence,

                semantic_candidates=semantic_candidates,

                final_candidates=final_candidates,

                response_time=response_time,

                prompt_tokens=prompt_tokens,

                completion_tokens=completion_tokens,

                total_tokens=total_tokens,

                estimated_cost_usd=estimated_cost_usd,

                estimated_cost_inr=estimated_cost_inr,

                tokens_saved=tokens_saved,

                usd_saved=usd_saved,

                inr_saved=inr_saved,

                gemini_call_avoided=gemini_call_avoided

            )

            db.add(analytics)

            db.commit()

            print("\n==============================")
            print("Analytics Logged Successfully")
            print("==============================")

        except Exception as e:

            print("\nAnalytics Logging Failed")

            print(e)

            db.rollback()

        finally:

            db.close()