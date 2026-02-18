from sqlalchemy import Column, Integer, String, Text
from database import Base

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    descripcion = Column(String, nullable=False)
    prioridad = Column(String(20), nullable=False)
    estado = Column(String(20), nullable=False)
