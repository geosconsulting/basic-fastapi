"""Runner for the basic-fastapi app.

Run locally with:

    python start.py

Then open http://127.0.0.1:8000/docs for the API docs.
"""

from __future__ import annotations

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
