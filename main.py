from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from auth import router as auth_router
from deps import get_current_user
from database import get_db
from models import Incidencia

app = FastAPI(
    title="Sistema incidencias",
    description="Author: Carolina Mateos",
    version="1.0.0"
)

class IncidenciaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=100)
    descripcion: str = Field(min_length=1, max_length=500)
    prioridad: str = Field(min_length=1, max_length=100)
    estado: str = Field(min_length=1, max_length=100)

class IncidenciaResponse(IncidenciaCreate):
    id: int
    class Config:
        from_attributes = True  # Pydantic v2
        
app.include_router(auth_router)

# -------------------------
# ENDPOINTS
# -------------------------

@app.get("/")
def root():
    return {"ok": True, "mensaje": "API con MySQL lista. Ve a /docs"}

@app.get("/incidencias", response_model=list[IncidenciaResponse])
def get_incidencias(db: Session = Depends(get_db)):
    return db.query(Incidencia).all()


@app.post("/incidencias", response_model=IncidenciaResponse, status_code=201)
def create_incidencia(
    incidencia: IncidenciaCreate,
    db: Session = Depends(get_db),
    username: str = Depends(get_current_user)
):
    nueva = Incidencia(titulo=incidencia.titulo, descripcion=incidencia.descripcion, prioridad=incidencia.prioridad, estado=incidencia.estado)
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@app.get("/me")
def read_me(username: str = Depends(get_current_user)):
    return {"usuario_autenticado": username}
