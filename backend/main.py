from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse

import traceback

print("Step 1 - FastAPI imported")

from backend.routes.recruitment_routes import router as recruitment_router
from backend.routes.dashboard_routes import router as dashboard_router

print("Step 2 - Routes imported")

app = FastAPI(
    title="TalentScout AI Backend",
    version="1.0.0"
)

print("Step 3 - App created")


# ==========================================================
# Global Exception Handler
# ==========================================================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    print("\n" + "=" * 80)
    print("INTERNAL SERVER ERROR")
    print("=" * 80)

    traceback.print_exc()

    print("=" * 80 + "\n")

    return JSONResponse(
        status_code=500,
        content={
            "detail": str(exc)
        }
    )


# ==========================================================
# Health Check
# ==========================================================

@app.get("/")
def root():

    return {
        "message": "TalentScout AI Backend Running"
    }


# ==========================================================
# Recruitment APIs
# ==========================================================

app.include_router(recruitment_router)


# ==========================================================
# Analytics Dashboard APIs
# ==========================================================

app.include_router(dashboard_router)

print("Step 4 - Routers included")