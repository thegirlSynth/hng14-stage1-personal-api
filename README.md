# HNG Stage 1 — Personal API

A lightweight REST API built with FastAPI, deployed on a VPS behind an Nginx reverse proxy.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Returns API status |
| GET | `/health` | Returns health check |
| GET | `/me` | Returns developer info |

All endpoints return `Content-Type: application/json` and HTTP `200`.

### Sample Responses

**GET /**
```json
{
  "message": "API is running"
}
```

**GET /health**
```json
{
  "message": "healthy"
}
```

**GET /me**
```json
{
  "name": "Cynthia Uche",
  "email": "cynthianuche@gmail.com",
  "github": "https://github.com/thegirlSynth"
}
```

## Tech Stack

- **Framework**: FastAPI
- **Server**: Uvicorn
- **Reverse Proxy**: Nginx
- **Process Manager**: systemd
- **Hosting**: AWS EC2

## Local Setup

```bash
git clone https://github.com/thegirlSynth/hng14-stage1-personal-api.git
cd hng14-stage1-personal-api

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.
