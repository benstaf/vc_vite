import asyncio
import json
import os
import re
import shutil
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, BackgroundTasks
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse

from config2 import TASK_STATUS, UPLOAD_DIR
from analysis import run_analysis_task

app = FastAPI()

# ── Static assets (Vite build output) ────────────────────────────────────────
# After running `npm run build` inside /frontend, the compiled SPA lands here.
FRONTEND_DIST = Path(__file__).parent / "frontend_dist"

if FRONTEND_DIST.exists():
    # Serve /assets/* and other static Vite artefacts
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")
else:
    # Fallback: keep the old Babel/UMD approach during development
    # until the first production build has been run.
    from templates import get_landing_page_html  # type: ignore[import]

# ── Favicon / public folder ───────────────────────────────────────────────────
PUBLIC_DIR = Path(__file__).parent / "static"
PUBLIC_DIR.mkdir(exist_ok=True)


def _serve_index() -> HTMLResponse:
    """Return the Vite-built index.html, or the legacy template as fallback."""
    index_path = FRONTEND_DIST / "index.html"
    if index_path.exists():
        return HTMLResponse(content=index_path.read_text(encoding="utf-8"))
    # Legacy fallback (Babel standalone)
    return HTMLResponse(content=get_landing_page_html())  # type: ignore[name-defined]


# ── SPA catch-all ─────────────────────────────────────────────────────────────
# React Router / future routing needs every non-API path to return index.html

@app.get("/", response_class=HTMLResponse)
async def root() -> HTMLResponse:
    return _serve_index()

@app.get("/favicon.ico")
async def favicon() -> FileResponse:
    fav = PUBLIC_DIR / "favicon.ico"
    if fav.exists():
        return FileResponse(str(fav))
    return FileResponse(str(FRONTEND_DIST / "favicon.ico")) if (FRONTEND_DIST / "favicon.ico").exists() else FileResponse(str(fav))


# ── API: Upload ───────────────────────────────────────────────────────────────

@app.post("/upload", response_model=None)
async def upload_endpoint(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
) -> JSONResponse | dict:
    """Saves the uploaded PDF and starts background analysis."""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M")
        safe_base = re.sub(r"[^A-Za-z0-9._-]+", "_", os.path.splitext(file.filename)[0])
        safe_name = f"{timestamp}_{safe_base}.pdf"
        file_path = os.path.join(UPLOAD_DIR, safe_name)

        with open(file_path, "wb") as buf:
            shutil.copyfileobj(file.file, buf)

        task_id = safe_name
        TASK_STATUS[task_id] = {"status": "queued"}
        background_tasks.add_task(run_analysis_task, task_id, file_path)

        return {"task_id": task_id}

    except Exception as exc:
        return JSONResponse(status_code=500, content={"message": str(exc)})


# ── API: SSE Progress Stream ──────────────────────────────────────────────────

@app.get("/stream/{task_id}")
async def stream_progress(task_id: str) -> EventSourceResponse:
    """Server-Sent Events endpoint — streams analysis progress to the frontend."""
    async def event_generator():
        last_status = None
        while True:
            status = TASK_STATUS.get(task_id, {"status": "not_found"})
            if status != last_status:
                yield {"data": json.dumps(status)}
                last_status = status
            if status.get("status") in ("completed", "error"):
                break
            await asyncio.sleep(0.5)

    return EventSourceResponse(event_generator())


# ── Privacy Policy ────────────────────────────────────────────────────────────

@app.get("/privacy_policy", response_class=HTMLResponse)
async def privacy_policy() -> HTMLResponse:
    try:
        from privacy_policy import PRIVACY_POLICY_HTML  # type: ignore[import]
        return HTMLResponse(content=PRIVACY_POLICY_HTML)
    except ImportError:
        return HTMLResponse(content="<h1>Privacy Policy</h1><p>Content not available.</p>")


# ── SPA fallback for any unmatched paths (e.g. /about, /results) ─────────────
# Keep this LAST so it doesn't shadow the API routes above.

@app.get("/{full_path:path}", response_class=HTMLResponse)
async def spa_fallback(full_path: str) -> HTMLResponse:
    # Don't intercept paths that look like static files from the dist folder
    if "." in full_path.split("/")[-1]:
        asset = FRONTEND_DIST / full_path
        if asset.exists():
            return FileResponse(str(asset))
    return _serve_index()


# ── Dev entrypoint ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main_vc2:app", host="0.0.0.0", port=8111, reload=True)
