import asyncio
from pathlib import Path
from typing import Annotated

import uvicorn
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

INDEX = Path(__file__).with_name("index.html")


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(INDEX, media_type="text/html")


@app.get("/pixel")
async def pixel(duration: Annotated[int, Query(ge=0, le=12_000)]) -> Response:
    await asyncio.sleep(duration / 1000.0)
    return Response(status_code=200, headers={"Cache-Control": "no-store"})


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, timeout_keep_alive=30)
