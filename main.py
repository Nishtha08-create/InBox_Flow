import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import get_settings
from database import init_db
from routes.auth_routes import router as auth_router
from routes.email_routes import router as email_router
from routes.draft_routes import router as draft_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

settings = get_settings()

app = FastAPI(
    title="InboxFlow API",
    description="AI-powered email sorting and reply drafting",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(email_router, prefix="/emails", tags=["Emails"])
app.include_router(draft_router, prefix="/drafts", tags=["Drafts"])


@app.on_event("startup")
async def startup():
    init_db()
    logger.info("InboxFlow API started - Database ready")


@app.get("/")
async def root():
    return {"message": "InboxFlow API is running", "version": "2.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
