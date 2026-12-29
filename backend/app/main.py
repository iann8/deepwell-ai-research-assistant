from fastapi import FastAPI

from app.api.routes import health

app = FastAPI(title="AI Research Assistant")
app.include_router(health.router)
