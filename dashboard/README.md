# 🎯 Hyperdashboard

Ein modernes, echtzeitfähiges Dashboard-System mit Python FastAPI Backend und React Frontend.

## ✨ Features

- �� **FastAPI Backend** - Moderne Python Web API
- ⚛️ **React Frontend** - Responsive Dashboard UI
- �� **Real-time Data** - Live-Datenvisualisierung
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

```bash
# Repository klonen
git clone <repository-url>
cd projekt_1_hyperdashboard

# Alle Services starten
docker-compose up -d

# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Lokale Entwicklung

```bash
# Backend starten
cd backend
pip install -r requirements.txt
python main.py

# Frontend starten (neues Terminal)
cd frontend
npm install
npm start
```

## 📁 Projektstruktur

```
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
```

## 🧪 Testing

```bash
# Backend Tests
cd backend && pytest

# Frontend Tests
cd frontend && npm test

# Alle Tests
npm run test:all
```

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
