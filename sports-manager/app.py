"""API didática de equipes, sem dados reais."""
import sqlite3
from contextlib import closing
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

class Team(BaseModel):
    name: str = Field(min_length=1, max_length=80)

def create_app():
    app = FastAPI(title="Sports Manager")
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.execute("CREATE TABLE teams (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)")

    @app.post("/teams", status_code=201)
    def add_team(team: Team):
        name = team.name.strip()
        if not name:
            raise HTTPException(422, "Nome vazio")
        try:
            with db, closing(db.cursor()) as cursor:
                cursor.execute("INSERT INTO teams(name) VALUES (?)", (name,))
                return {"id": cursor.lastrowid, "name": name}
        except sqlite3.IntegrityError:
            raise HTTPException(409, "Equipe já cadastrada")

    @app.get("/teams")
    def list_teams():
        with closing(db.cursor()) as cursor:
            return [{"id": i, "name": n} for i, n in cursor.execute(
                "SELECT id, name FROM teams ORDER BY id"
            )]

    return app

app = create_app()
