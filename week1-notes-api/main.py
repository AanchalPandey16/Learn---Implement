from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

notes = []
next_id = 1


class NoteCreate(BaseModel):
    text: str


@app.get("/")
def home():
    return {"message": "Hello, World!"}


@app.get("/notes")
def get_notes():
    return notes


@app.post("/notes")
def create_note(note: NoteCreate):
    global next_id
    new_note = {"id": next_id, "text": note.text}
    notes.append(new_note)
    next_id += 1
    return new_note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": f"Note with id {note_id} deleted."}

    raise HTTPException(status_code=404, detail="Note not found")

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: NoteCreate):
    for existing_note in notes:
        if existing_note["id"] == note_id:
            existing_note["text"] = note.text
            return existing_note

    raise HTTPException(status_code=404, detail="Note not found")