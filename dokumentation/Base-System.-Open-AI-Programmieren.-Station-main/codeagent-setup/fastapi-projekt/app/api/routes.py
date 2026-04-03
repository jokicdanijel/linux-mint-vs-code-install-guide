from fastapi import APIRouter
from app.api import endpoints  # Importieren Sie die Endpunkte aus dem entsprechenden Modul

router = APIRouter()

def setup_routes(app):
    router.include_router(endpoints.some_endpoint.router, prefix="/some", tags=["some"])
    router.include_router(endpoints.another_endpoint.router, prefix="/another", tags=["another"])
    
    app.include_router(router)