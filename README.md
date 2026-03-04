cd # Portfolio avec chatbot

Portfolio complet avec un chatbot pour guider les visiteurs.  
**Backend : FastAPI** · **Frontend : React (Vite)**

## Démarrage

### 1. Backend (FastAPI)

```bash
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API disponible : http://localhost:8000  
Documentation : http://localhost:8000/docs  

### 2. Frontend (React)

```bash
cd frontend
npm install
npm run dev
```

Site : http://localhost:3000  

Le frontend est configuré pour appeler le backend via le proxy Vite (`/api` → `http://localhost:8000`).

## Données du portfolio

Modifiez `backend/data/portfolio_info.json` pour personnaliser :

- **profile** : nom, titre, bio, email, LinkedIn, GitHub  
- **skills** : compétences par catégorie  
- **projects** : projets avec description et technologies  
- **experience** : expériences professionnelles  
- **education** : formation  

Le chatbot répond aux questions sur ces sections (compétences, projets, expérience, formation, contact).

## Structure

```
mon-portfolio-ia/
├── backend/           # FastAPI
│   ├── main.py
│   ├── app/
│   │   └── api/
│   │       ├── portfolio.py   # GET /api/portfolio, /profile, /skills, etc.
│   │       └── chatbot.py    # POST /api/chat/message
│   └── data/
│       └── portfolio_info.json
├── frontend/          # React (Vite)
│   └── src/
│       ├── App.jsx
│       ├── components/
│       │   ├── Chatbot.jsx
│       │   ├── Header.jsx, Hero.jsx, Skills.jsx, Projects.jsx, etc.
│       └── main.jsx
└── README.md
```
