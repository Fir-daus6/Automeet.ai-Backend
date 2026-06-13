# Automeet Backend

## Setup

1. Open a terminal in `automeet-backend`
2. Create a virtual environment:

```powershell
python -m venv .venv
```

3. Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
pip install -r requirements.txt
```

5. Ensure `.env` exists with your database settings.

## Run the backend

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Then visit `http://127.0.0.1:8000/docs`.

## Test

There are currently no runnable tests in `app/tests/` yet.
Once you add tests, run:

```powershell
pytest
```
