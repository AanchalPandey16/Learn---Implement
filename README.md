# Notes API

A simple CRUD API built with FastAPI. Notes are stored in memory.

## Endpoints
- GET /notes
- POST /notes
- PUT /notes/{id}
- DELETE /notes/{id}

## Run
```
pip install -r requirements.txt
uvicorn main:app --reload
```
Then open http://127.0.0.1:8000/docs