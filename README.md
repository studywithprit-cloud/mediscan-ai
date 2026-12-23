# MediScan Upload Demo

Explore the request and error-handling flow for uploading a medicine-package image.

**Python · FastAPI**

## How it works

The root route serves the upload form. `/health` reports service and analysis availability. `/scan` validates uploads and reports that analysis is unavailable.

## Run locally

Start a local FastAPI instance in an activated virtual environment.

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

## What to check

Open `http://127.0.0.1:8000/health` and check that analysis is unavailable. Try the form with a sample image free of patient information.

## Scope and limitations

Uploads are limited to 5 MB and accepted formats are JPEG, PNG and WebP. `/scan` returns HTTP 503 until a model is available. The application cannot authenticate medicine or determine whether it is safe to use.
