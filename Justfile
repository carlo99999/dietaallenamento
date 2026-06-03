# BJJ Tracker — task runner
# Uso: `just` per la lista, `just up` per avviare tutto.

# Variabili sovrascrivibili: `just up port=8010`
python := "python3.13"
port := "8000"

# Mostra le ricette disponibili
default:
    @just --list

# Installa tutto (venv backend + deps, node_modules frontend)
setup: setup-backend setup-frontend

# Backend: crea il venv (se manca) e installa le dipendenze Python
setup-backend:
    #!/usr/bin/env bash
    set -euo pipefail
    cd backend
    if [ ! -d .venv ]; then {{python}} -m venv .venv; fi
    .venv/bin/pip install -q --upgrade pip
    .venv/bin/pip install -q -r requirements.txt
    echo "✅ backend pronto"

# Frontend: installa i pacchetti npm
setup-frontend:
    cd frontend && npm install

# Avvia TUTTO: backend (FastAPI) + frontend (Vite) insieme
up: setup
    #!/usr/bin/env bash
    set -euo pipefail
    trap 'kill 0' EXIT
    echo "🥋 Backend  -> http://localhost:{{port}}/docs"
    echo "⚛️  Frontend -> http://localhost:5173"
    ( cd backend && .venv/bin/uvicorn app.main:app --reload --port {{port}} ) &
    ( cd frontend && npm run dev ) &
    wait

# Solo backend
backend: setup-backend
    cd backend && .venv/bin/uvicorn app.main:app --reload --port {{port}}

# Backend in locale MA connesso al Postgres su Railway (URL pubblico, preso al volo)
backend-cloud: setup-backend
    #!/usr/bin/env bash
    set -euo pipefail
    export DATABASE_URL=$(railway variables --service Postgres --json | python3 -c "import sys,json;print(json.load(sys.stdin)['DATABASE_PUBLIC_URL'])")
    echo "🐘 DB: $(echo "$DATABASE_URL" | sed -E 's#//[^@]*@#//***@#')"
    cd backend && .venv/bin/uvicorn app.main:app --reload --port {{port}}

# Avvia tutto in locale col Postgres cloud (backend-cloud + frontend)
up-cloud: setup
    #!/usr/bin/env bash
    set -euo pipefail
    trap 'kill 0' EXIT
    export DATABASE_URL=$(railway variables --service Postgres --json | python3 -c "import sys,json;print(json.load(sys.stdin)['DATABASE_PUBLIC_URL'])")
    echo "🐘 DB: $(echo "$DATABASE_URL" | sed -E 's#//[^@]*@#//***@#')"
    echo "⚛️  Frontend -> http://localhost:5173"
    ( cd backend && .venv/bin/uvicorn app.main:app --reload --port {{port}} ) &
    ( cd frontend && npm run dev ) &
    wait

# Solo frontend
frontend:
    cd frontend && npm run dev

# Test backend (pytest) + type-check/build frontend
test:
    cd backend && .venv/bin/python -m pytest -q
    cd frontend && npm run build

# Reset del database (cancella i dati personali)
reset-db:
    rm -f backend/data.db && echo "🗑️  data.db cancellato"
