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
  "name": "Your Full Name",
  "email": "you@example.com",
  "github": "https://github.com/yourusername"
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

## Deployment

The API runs on a non-public port (8000) on an AWS EC2 instance. Nginx proxies public traffic on port 80/443 to the app.

### Nginx config (simplified)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Persistent process

The app is managed by systemd and restarts automatically on failure or reboot.

```bash
sudo systemctl enable hng-api
sudo systemctl start hng-api
```

## Live URL

`https://hngpriestess.duckdns.org`
