from __future__ import annotations

from io import BytesIO
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from PIL import Image, UnidentifiedImageError

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
MAX_IMAGE_DIMENSION = 8_000
STATIC_DIR = Path(__file__).resolve().parent / "static"

app = FastAPI(title="Image upload inspector", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "analysis": "unavailable"}


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/scan")
def unavailable():
    raise HTTPException(503, "Medicine analysis is unavailable. Use /inspect for file details only.")


@app.post("/inspect")
async def inspect_image(file: UploadFile = File(...)):
    try:
        content = await file.read(MAX_UPLOAD_BYTES + 1)
    finally:
        await file.close()
    if not content:
        raise HTTPException(status_code=400, detail="Choose an image to continue.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="The image must be 5 MB or smaller.")

    try:
        with Image.open(BytesIO(content)) as image:
            if getattr(image, "is_animated", False):
                raise HTTPException(status_code=415, detail="Choose a single still image, not an animation.")
            if image.format not in {"JPEG", "PNG", "WEBP"}:
                raise HTTPException(status_code=415, detail="Use a JPEG, PNG, or WebP image.")
            if max(image.size) > MAX_IMAGE_DIMENSION:
                raise HTTPException(status_code=413, detail="The image dimensions are too large.")
            kind, (width, height) = image.format, image.size
            if width * height > 12_000_000:
                raise HTTPException(413, "Use an image up to 12 megapixels.")
            image.verify()
        with Image.open(BytesIO(content)) as decoded:
            decoded.load()
    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
        raise HTTPException(status_code=400, detail="The uploaded file is not a valid image.") from error

    return {"format": kind, "width": width, "height": height, "bytes": len(content)}
