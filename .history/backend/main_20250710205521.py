"""
🎯 Hyperdashboard FastAPI Backend
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

# Import Data Management Routes
try:
    from api.data_routes import router as data_router

    DATA_ROUTES_AVAILABLE = True
except ImportError:
    DATA_ROUTES_AVAILABLE = False

app = FastAPI(
    title="Hyperdashboard API",
    description="Modern Dashboard Backend with Real-time Data and Data Management",
    version="1.0.0",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Data Management Routes if available
if DATA_ROUTES_AVAILABLE:
    app.include_router(data_router)


# Data Models
class DashboardWidget(BaseModel):
    id: str
    title: str
    type: str
    data: dict
    config: Optional[dict] = None


class DashboardData(BaseModel):
    widgets: List[DashboardWidget]
    metadata: dict


# API Routes
@app.get("/")
async def root():
    return {"message": "Hyperdashboard API v1.0", "status": "active"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2025-07-09T21:45:00Z"}


@app.get("/api/dashboard", response_model=DashboardData)
async def get_dashboard_data():
    """Fetch complete dashboard configuration and data"""
    sample_widgets = [
        DashboardWidget(
            id="widget_1",
            title="System Metrics",
            type="chart",
            data={
                "labels": ["CPU", "Memory", "Disk"],
                "values": [65, 78, 45],
                "colors": ["#FF6384", "#36A2EB", "#FFCE56"],
            },
        ),
        DashboardWidget(
            id="widget_2",
            title="Real-time Activity",
            type="timeline",
            data={
                "events": [
                    {"time": "21:45", "event": "User login", "status": "success"},
                    {"time": "21:44", "event": "Data sync", "status": "completed"},
                    {"time": "21:43", "event": "Backup created", "status": "success"},
                ]
            },
        ),
    ]

    return DashboardData(
        widgets=sample_widgets,
        metadata={
            "last_update": "2025-07-09T21:45:00Z",
            "total_widgets": len(sample_widgets),
            "refresh_rate": 30,
        },
    )


@app.post("/api/widget")
async def create_widget(widget: DashboardWidget):
    """Create a new dashboard widget"""
    # TODO: Implement widget creation logic
    return {"message": f"Widget '{widget.title}' created", "id": widget.id}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
