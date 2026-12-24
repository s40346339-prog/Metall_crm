import os
from typing import Optional
from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

app = FastAPI(title="Chelyabinsk Tenders API", version="1.0.0")
API_TOKEN = os.getenv("API_TOKEN", "").strip()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)

def verify_auth(authorization: Optional[str]) -> None:
    if not API_TOKEN:
        return
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Требуется Bearer-токен")
    if authorization.replace("Bearer ", "", 1).strip() != API_TOKEN:
        raise HTTPException(status_code=403, detail="Неверный токен доступа")

@app.options("/{rest_of_path:path}")
def preflight_handler(rest_of_path: str) -> Response:
    return Response(status_code=204)

@app.get("/api/health")
def health(authorization: Optional[str] = Header(default=None)):
    verify_auth(authorization)
    return {"status": "ok", "region": "Челябинская область (74)", "auth_required": bool(API_TOKEN)}

@app.get("/api/tenders")
def get_tenders(
    q: str = Query(default=""),
    refresh: bool = Query(default=False),
    authorization: Optional[str] = Header(default=None),
):
    verify_auth(authorization)
    items = []
    return {"items": items, "query": q, "refresh": refresh, "count": len(items)}
