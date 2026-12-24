from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Pipeline demo API")

# In-memory storage: data is lost on restart. Replace with a database later.
notes: dict[int, str] = {}


class NoteIn(BaseModel):
    text: str = Field(min_length=1, max_length=500)


class Note(NoteIn):
    id: int


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/notes", status_code=201)
async def create_note(note: NoteIn) -> Note:
    note_id = len(notes) + 1
    notes[note_id] = note.text
    return Note(id=note_id, text=note.text)


@app.get("/notes/{note_id}")
async def get_note(note_id: int) -> Note:
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return Note(id=note_id, text=notes[note_id])
