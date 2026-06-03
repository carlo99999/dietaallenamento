# BJJ Tracker — Ipertrofia + T1D

App full-stack per gestire la scheda di allenamento e nutrizione di un atleta
BJJ agonista, **diabetico tipo 1**, in lean bulk 85→90 kg con focus ipertrofia
upper body. La scheda completa di riferimento è in
[`scheda-bjj-ipertrofia-t1d.md`](./scheda-bjj-ipertrofia-t1d.md).

## Stack

| Parte | Tecnologia |
|-------|-----------|
| Backend | Python 3.13 · FastAPI · SQLModel · SQLite |
| Frontend | React 18 · Vite · TypeScript (mobile-first) |
| Persistenza | Postgres in produzione (Railway, via `DATABASE_URL`) · SQLite locale di fallback · single-user, no auth |

## Funzionalità

- **Scheda**: programma pesi (split 3 e 4 giorni), periodizzazione 12 settimane, settimana tipo, recupero, consigli — tutto servito dal backend.
- **Log allenamenti**: registra carichi/serie/reps/RIR per esercizio, con **suggerimento di doppia progressione** automatico.
- **Dieta (sola lettura)**: target calorie/macro, strategia glicemica peri-workout, giornata tipo, integrazione, alimenti consigliati/da limitare.
- **Peso & readiness**: media mobile 7gg verso i 90 kg con consiglio di rate-of-gain; readiness (sonno/DOMS/motivazione/HRV) con autoregolazione.
- **Dashboard**: piano di oggi (BJJ + pesi), metriche peso, promemoria allenamento.

## Avvio

Servono **due terminali** (backend + frontend).

### 1. Backend (porta 8000)

```bash
cd backend
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --reload --port 8000
```

- API docs interattive: http://localhost:8000/docs
- Il database SQLite viene creato automaticamente al primo avvio (`backend/data.db`).

> Nota: se la porta 8000 è occupata, avvia su un'altra porta (es. `--port 8010`)
> e aggiorna il `target` del proxy in `frontend/vite.config.ts`.

### 2. Frontend (porta 5173)

```bash
cd frontend
npm install
npm run dev
```

Apri http://localhost:5173. Il frontend chiama il backend via proxy Vite (`/api` → `:8000`).

### Uso dal telefono (in palestra)

Il dev server Vite è esposto sulla rete locale (`host: true`). Dal telefono apri
`http://<IP-del-tuo-PC>:5173` (stessa rete Wi-Fi). Il proxy inoltra le chiamate al backend.

## Deploy (Railway)

App live: **https://dieta-app-production.up.railway.app**

L'app è un **singolo servizio** Railway: il `Dockerfile` (multi-stage) builda il
frontend e lo fa servire dal backend FastAPI. Il database è un **Postgres**
gestito da Railway; `DATABASE_URL` sul servizio è un reference a `${{Postgres.DATABASE_URL}}`.

### Re-deploy

Dalla root del progetto (autenticati con `railway login`):

```bash
railway up --service dieta-app        # carica il codice locale e ribuilda
```

### Auto-deploy da GitHub (opzionale)

Il collegamento GitHub→Railway va abilitato dalla **dashboard** Railway
(Settings → Source → Connect Repo `carlo99999/dietaallenamento`), perché richiede
l'autorizzazione OAuth dell'app GitHub di Railway. Una volta connesso, ogni
`git push` su `main` farà partire un deploy automatico.

## Test

```bash
cd backend
.venv/bin/python -m pytest -q     # 6 test API
```

```bash
cd frontend
npm run build                     # type-check (tsc) + build di produzione
```

## Struttura

```
backend/
├── app/
│   ├── main.py            # app FastAPI + CORS + router
│   ├── database.py        # engine SQLite + sessione
│   ├── models.py          # tabelle SQLModel + schemi create
│   ├── program_data.py    # dati strutturati della scheda (sola lettura)
│   └── routers/
│       ├── program.py     # GET scheda/split/giorno (include la dieta di riferimento)
│       ├── workouts.py    # log sedute + serie + progressione
│       └── metrics.py     # peso (media mobile) + readiness
├── tests/test_api.py
└── requirements.txt

frontend/
├── src/
│   ├── App.tsx            # navigazione a tab
│   ├── api.ts             # client fetch
│   ├── types.ts           # tipi (mirror del backend)
│   └── pages/             # Dashboard, Program, Workouts, Nutrition, Weight
├── vite.config.ts         # proxy /api -> :8000
└── package.json
```

## Note cliniche

La gestione glicemica e i numeri insulinici (bolo, basale, correzioni) vanno
definiti col team diabetologico. La strategia glicemica peri-workout nel tab
**Dieta** è materiale di riferimento, non prescrizione.
