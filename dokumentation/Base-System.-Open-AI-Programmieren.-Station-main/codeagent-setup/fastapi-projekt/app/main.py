from fastapi import FastAPI
from app.api.routes import setup_routes

app = FastAPI()

# Middleware can be added here if needed

setup_routes(app)