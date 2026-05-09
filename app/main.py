import os

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.routers import analyze
from db.database import init_db

init_db()

app = FastAPI()
app.include_router(analyze.router)

FRONTEND_PATH = os.getenv("FRONTEND_PATH", "frontend")

app.mount("/static", StaticFiles(directory=FRONTEND_PATH), name="static")


@app.get("/", response_class=FileResponse)
def root():
    return FileResponse(os.path.join(FRONTEND_PATH, "index.html"))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
