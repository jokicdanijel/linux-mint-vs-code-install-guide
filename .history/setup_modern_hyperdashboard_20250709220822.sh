#!/usr/bin/env bash

set -e


# 🚀 Modernes Hyperdashboard Setup Script
echo "🚀 Initialisiere modernes Hyperdashboard-Projekt..."

# Projektpfade
ROOT="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
BACKEND="$ROOT/backend"
FRONTEND="$ROOT/frontend" 
DATA="$ROOT/data"
DOCS="$ROOT/docs"
TESTS="$ROOT/tests"
SCRIPTS="$ROOT/scripts"
CONFIG="$ROOT/config"

# Projekt-Verzeichnisse erstellen
echo "📁 Erstelle Projektstruktur..."
mkdir -p "$BACKEND"/{api,core,models,services,utils}
mkdir -p "$FRONTEND"/{src/{components,pages,hooks,utils,styles},public,build}
mkdir -p "$DATA"/{raw,processed,exports,cache}
mkdir -p "$DOCS"/{api,user,dev}
mkdir -p "$TESTS"/{unit,integration,e2e}
mkdir -p "$SCRIPTS"/{deploy,data,maintenance}
mkdir -p "$CONFIG"/{development,production,testing}
mkdir -p "$ROOT"/.github/workflows
mkdir -p "$ROOT"/.vscode

# Python Backend Setup
echo "🐍 Erstelle Python Backend..."
python3 -m venv "$BACKEND/.venv"

cat <<EOF > "$BACKEND/requirements.txt"
# FastAPI & Web Framework
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Database & ORM
sqlalchemy==2.0.23
alembic==1.13.1
psycopg2-binary==2.9.9
redis==5.0.1

# Data & Analytics
pandas==2.1.3
numpy==1.25.2
plotly==5.17.0
dash==2.14.2

# Authentication & Security
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Development & Testing
pytest==7.4.3
pytest-asyncio==0.21.1
black==23.11.0
isort==5.12.0
mypy==1.7.1
pre-commit==3.6.0
EOF

cat <<EOF > "$BACKEND/main.py"
"""
🎯 Hyperdashboard FastAPI Backend
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Hyperdashboard API",
    description="Modern Dashboard Backend with Real-time Data",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
                "colors": ["#FF6384", "#36A2EB", "#FFCE56"]
            }
        ),
        DashboardWidget(
            id="widget_2", 
            title="Real-time Activity",
            type="timeline",
            data={
                "events": [
                    {"time": "21:45", "event": "User login", "status": "success"},
                    {"time": "21:44", "event": "Data sync", "status": "completed"},
                    {"time": "21:43", "event": "Backup created", "status": "success"}
                ]
            }
        )
    ]
    
    return DashboardData(
        widgets=sample_widgets,
        metadata={
            "last_update": "2025-07-09T21:45:00Z",
            "total_widgets": len(sample_widgets),
            "refresh_rate": 30
        }
    )

@app.post("/api/widget")
async def create_widget(widget: DashboardWidget):
    """Create a new dashboard widget"""
    # TODO: #1 Implement widget creation logic
    return {"message": f"Widget '{widget.title}' created", "id": widget.id}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
EOF

# React Frontend Setup
echo "⚛️ Erstelle React Frontend..."
cat <<EOF > "$FRONTEND/package.json"
{
  "name": "hyperdashboard-frontend",
  "version": "1.0.0",
  "description": "Modern React Dashboard Frontend",
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.8.0",
    "axios": "^1.6.0",
    "recharts": "^2.8.0",
    "react-query": "^3.39.3",
    "@mui/material": "^5.14.0",
    "@emotion/react": "^11.11.0",
    "@emotion/styled": "^11.11.0",
    "react-grid-layout": "^1.4.0"
  },
  "devDependencies": {
    "react-scripts": "^5.0.1",
    "@types/react": "^18.2.0",
    "@types/react-dom": "^18.2.0",
    "typescript": "^5.0.0"
  },
  "browserslist": { 
    "production": [
      ">0.2%",
      "not dead",
      "not op_mini all"
    ],
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  }
}
EOF

cat <<EOF > "$FRONTEND/src/App.tsx"
import React, { useState, useEffect } from 'react';
import './App.css';

interface Widget {
  id: string;
  title: string;
  type: string;
  data: any;
}

function App() {
  const [widgets, setWidgets] = useState<Widget[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/dashboard');
      const data = await response.json();
      setWidgets(data.widgets);
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">🔄 Loading Hyperdashboard...</div>;
  }

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎯 Hyperdashboard</h1>
        <p>Modern Data Visualization Platform</p>
      </header>
      
      <main className="dashboard-grid">
        {widgets.map((widget) => (
          <div key={widget.id} className="widget-card">
            <h3>{widget.title}</h3>
            <div className="widget-content">
              {widget.type === 'chart' && (
                <div className="chart-widget">
                  {widget.data.labels?.map((label: string, index: number) => (
                    <div key={label} className="chart-item">
                      <span>{label}: {widget.data.values[index]}%</span>
                      <div 
                        className="progress-bar"
                        style={{ 
                          width: \`\${widget.data.values[index]}%\`,
                          backgroundColor: widget.data.colors[index]
                        }}
                      />
                    </div>
                  ))}
                </div>
              )}
              
              {widget.type === 'timeline' && (
                <div className="timeline-widget">
                  {widget.data.events?.map((event: any, index: number) => (
                    <div key={index} className={\`timeline-item \${event.status}\`}>
                      <span className="time">{event.time}</span>
                      <span className="event">{event.event}</span>
                      <span className="status">{event.status}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}
      </main>
    </div>
  );
}

export default App;
EOF

cat <<EOF > "$FRONTEND/src/App.css"
.App {
  text-align: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  color: white;
}

.App-header {
  padding: 20px;
  background: rgba(0,0,0,0.1);
}

.App-header h1 {
  margin: 0;
  font-size: 2.5em;
  font-weight: 300;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.widget-card {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 20px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: transform 0.3s ease;
}

.widget-card:hover {
  transform: translateY(-5px);
}

.chart-widget .chart-item {
  margin: 10px 0;
  text-align: left;
}

.progress-bar {
  height: 8px;
  border-radius: 4px;
  margin-top: 5px;
  transition: width 0.5s ease;
}

.timeline-widget .timeline-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.timeline-item .time {
  font-weight: bold;
  color: #FFD700;
}

.timeline-item.success .status {
  color: #4CAF50;
}

.timeline-item.completed .status {
  color: #2196F3;
}

.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  font-size: 1.5em;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}
EOF

# Docker Setup
echo "🐳 Erstelle Docker Configuration..."
cat <<EOF > "$ROOT/docker-compose.yml"
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/hyperdashboard
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./backend:/app
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    environment:
      - REACT_APP_API_URL=http://localhost:8000

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=hyperdashboard
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
EOF

cat <<EOF > "$BACKEND/Dockerfile"
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

cat <<EOF > "$FRONTEND/Dockerfile"
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

EXPOSE 3000

CMD ["npm", "start"]
EOF

# GitHub Actions CI/CD
echo "🔄 Erstelle CI/CD Pipeline..."
cat <<EOF > "$ROOT/.github/workflows/ci-cd.yml"
name: Hyperdashboard CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: password
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install Python dependencies
      run: |
        cd backend
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run Python tests
      run: |
        cd backend
        pytest --cov=. --cov-report=xml
    
    - name: Set up Node.js
      uses: actions/setup-node@v4
      with:
        node-version: '18'
    
    - name: Install Node dependencies
      run: |
        cd frontend
        npm install
    
    - name: Run Frontend tests
      run: |
        cd frontend
        npm test -- --coverage --watchAll=false

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Deploy to production
      run: |
        echo "🚀 Deploying to production..."
        # Add your deployment logic here
EOF

# VS Code Configuration
echo "🎛️ Erstelle VS Code Configuration..."
cat <<EOF > "$ROOT/.vscode/settings.json"
{
    "python.defaultInterpreterPath": "./backend/.venv/bin/python",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false,
    "python.linting.flake8Enabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "files.associations": {
        "*.md": "markdown"
    },
    "typescript.preferences.importModuleSpecifier": "relative",
    "emmet.includeLanguages": {
        "typescript": "html",
        "typescriptreact": "html"
    }
}
EOF

cat <<EOF > "$ROOT/.vscode/launch.json"
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: FastAPI",
            "type": "python",
            "request": "launch",
            "program": "\${workspaceFolder}/backend/main.py",
            "console": "integratedTerminal",
            "cwd": "\${workspaceFolder}/backend"
        },
        {
            "name": "React: Debug",
            "type": "node",
            "request": "launch",
            "cwd": "\${workspaceFolder}/frontend",
            "runtimeExecutable": "npm",
            "runtimeArgs": ["start"]
        }
    ]
}
EOF

cat <<EOF > "$ROOT/.vscode/tasks.json"
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Start Backend",
            "type": "shell",
            "command": "cd backend && python main.py",
            "group": "build",
            "presentation": {
                "echo": true,
                "reveal": "always",
                "panel": "new"
            }
        },
        {
            "label": "Start Frontend",
            "type": "shell",
            "command": "cd frontend && npm start",
            "group": "build",
            "presentation": {
                "echo": true,
                "reveal": "always",
                "panel": "new"
            }
        },
        {
            "label": "Run Tests",
            "type": "shell",
            "command": "cd backend && pytest && cd ../frontend && npm test",
            "group": "test"
        }
    ]
}
EOF

# Projekt-Dokumentation
echo "📚 Erstelle Dokumentation..."
cat <<EOF > "$ROOT/README.md"
# 🎯 Hyperdashboard

Ein modernes, echtzeitfähiges Dashboard-System mit Python FastAPI Backend und React Frontend.

## ✨ Features

- 🚀 **FastAPI Backend** - Moderne Python Web API
- ⚛️ **React Frontend** - Responsive Dashboard UI
- 📊 **Real-time Data** - Live-Datenvisualisierung
- 🐳 **Docker Support** - Containerisierte Deployment
- 🔄 **CI/CD Pipeline** - Automatisierte Tests und Deployment
- 📱 **Responsive Design** - Mobile-friendly Interface

## 🛠️ Technologie-Stack

### Backend
- **FastAPI** - Web Framework
- **SQLAlchemy** - ORM
- **PostgreSQL** - Datenbank
- **Redis** - Caching
- **Pydantic** - Data Validation

### Frontend
- **React 18** - UI Framework
- **TypeScript** - Type Safety
- **Material-UI** - UI Components
- **Recharts** - Data Visualization
- **React Query** - Data Fetching

## 🚀 Quick Start

### Mit Docker (Empfohlen)

\`\`\`bash
# Repository klonen
git clone <repository-url>
cd projekt_1_hyperdashboard

# Alle Services starten
docker-compose up -d

# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
\`\`\`

### Lokale Entwicklung

\`\`\`bash
# Backend starten
cd backend
pip install -r requirements.txt
python main.py

# Frontend starten (neues Terminal)
cd frontend
npm install
npm start
\`\`\`

## 📁 Projektstruktur

\`\`\`
projekt_1_hyperdashboard/
├── backend/                 # Python FastAPI Backend
│   ├── api/                # API Routes
│   ├── core/               # Core Logic
│   ├── models/             # Database Models
│   └── services/           # Business Logic
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── components/     # UI Components
│   │   ├── pages/          # Page Components
│   │   └── hooks/          # Custom Hooks
├── data/                   # Data Storage
├── docs/                   # Dokumentation
├── tests/                  # Test Suites
└── scripts/                # Deployment Scripts
\`\`\`

## 🧪 Testing

\`\`\`bash
# Backend Tests
cd backend && pytest

# Frontend Tests
cd frontend && npm test

# Alle Tests
npm run test:all
\`\`\`

## 📊 API Dokumentation

- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔄 Development Workflow

1. **Feature Development**: Arbeiten Sie in Feature-Branches
2. **Testing**: Automatische Tests bei jedem Push
3. **Code Review**: Pull Requests vor Merge
4. **Deployment**: Automatisch bei Merge in main

## 📈 Monitoring & Logs

- **Health Check**: GET /health
- **Metrics**: Integrierte Monitoring-Endpoints
- **Logs**: Strukturierte JSON-Logs

## 🛡️ Security

- CORS-Konfiguration
- Input-Validierung mit Pydantic
- Environment-basierte Konfiguration
- SQL-Injection-Schutz durch SQLAlchemy

## 🤝 Contributing

1. Fork das Repository
2. Erstellen Sie einen Feature-Branch
3. Committen Sie Ihre Änderungen
4. Erstellen Sie einen Pull Request

## 📄 License

MIT License - siehe LICENSE.md

---

**Erstellt mit ❤️ für moderne Dashboard-Anwendungen**
EOF

# Git Configuration aktualisieren
echo "🔧 Aktualisiere Git Configuration..."
cat <<EOF > "$ROOT/.gitignore"
# Python
__pycache__/
*.py[cod]
*\$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Virtual environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.npm
.yarn-integrity

# React build
frontend/build/

# Database
*.db
*.sqlite

# Logs
logs/
*.log

# Environment variables
.env.local
.env.development.local
.env.test.local
.env.production.local

# Docker
.docker/

# Backup files
dokumentation/memory/backup/
*.backup
*.bak

# Temporary files
*.tmp
*.temp
.cache/
EOF

# Make scripts executable
chmod +x "$ROOT/setup_modern_hyperdashboard.sh"

echo ""
echo "🎉 Modernes Hyperdashboard Setup abgeschlossen!"
echo ""
echo "📋 Nächste Schritte:"
echo "   1. cd $ROOT"
echo "   2. docker-compose up -d     # Startet alle Services"
echo "   3. http://localhost:3000    # Frontend Dashboard"
echo "   4. http://localhost:8000/docs # API Dokumentation"
echo ""
echo "🛠️ Entwicklung:"
echo "   • Backend: cd backend && python main.py"
echo "   • Frontend: cd frontend && npm start"
echo "   • Tests: pytest (backend) && npm test (frontend)"
echo ""
echo "✅ Projekt ist bereit für moderne Dashboard-Entwicklung!"

# Ende des Skripts
EOF
# Make the script executable
chmod +x "$ROOT/setup_modern_hyperdashboard.sh"
# End of script
# Ende des Skripts
echo "✅ Setup-Skript erfolgreich erstellt: $ROOT/setup_modern_hyperdashboard.sh"