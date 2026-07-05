# essay-co-writer

AI essay co-writer for academics

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, httpx, pydantic

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t essay-co-writer .
docker run -p 8000:8000 essay-co-writer
```
