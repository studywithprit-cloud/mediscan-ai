# Image upload inspector

This FastAPI exercise reports the format, dimensions and byte count of a sample JPEG, PNG or WebP. The historical repository name refers to an earlier idea. There is no medical classifier. The old /scan route returns 503.

Install requirements.txt and httpx in a virtual environment. Run python -m uvicorn app:app and visit http://127.0.0.1:8000. Run python -m unittest -v to exercise /inspect using generated images.

Use fictional samples only. Uploads may be buffered by the server. The app does not retain copies or return EXIF fields. Limits are 5 MiB, 8000 pixels per side and 12 megapixels. Keep this development server local.

## Reject animations in the image metadata inspector

Use a still image. The inspector rejects animated uploads with HTTP 415 and does not diagnose conditions.
