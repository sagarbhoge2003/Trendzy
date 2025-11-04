from fastapi import FastAPI
from app.core.config import settings
from app.db.base import Base, engine
from app.models import user_model
from app.api.v1.routes import user_routes

app = FastAPI(title="Trendzy API", version="1.0")

# Create DB tables
Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)


@app.get("/")
def root():
    return {"message": "Welcome to Trendzy API 🚀"}
