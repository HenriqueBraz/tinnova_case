from fastapi import FastAPI
from app.routers.auth_router import router as auth_router
from app.routers.vehicle_router import router as vehicle_router
from app.database.connection import engine, Base


app = FastAPI( title="API de Veículos Tinnova_Case", version="1.0.0")

Base.metadata.create_all(bind=engine)
app.include_router(auth_router)
app.include_router(vehicle_router)