# weather-backend

FastAPI backend for a weather app.

## Setup

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

## API

- `POST /favourites` body: `{ "city": "London" }`
- `GET /favourites`
- `DELETE /favourites/{city}`

Favourites are stored in `data/favourites.json`.

CORS is enabled for `http://localhost:5173`.

