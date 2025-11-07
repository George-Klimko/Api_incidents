from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from . import crud, models, schemas
from .database import SessionLocal, engine, get_db

# Создаем таблицы
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Incident Tracker API",
    description="API для учета инцидентов",
    version="1.0.0"
)

@app.post("/incidents/", response_model=schemas.IncidentResponse, status_code=201)
def create_incident(incident: schemas.IncidentCreate, db: Session = Depends(get_db)):
    """
    Создать новый инцидент
    """
    return crud.create_incident(db=db, incident=incident)

@app.get("/incidents/", response_model=List[schemas.IncidentResponse])
def read_incidents(
    skip: int = 0,
    limit: int = 100,
    status: Optional[schemas.IncidentStatus] = Query(None, description="Фильтр по статусу"),
    source: Optional[schemas.IncidentSource] = Query(None, description="Фильтр по источнику"),
    db: Session = Depends(get_db)
):
    """
    Получить список инцидентов с возможностью фильтрации
    """
    incidents = crud.get_incidents(
        db=db, 
        skip=skip, 
        limit=limit,
        status=status,
        source=source
    )
    return incidents

@app.get("/incidents/{incident_id}", response_model=schemas.IncidentResponse)
def read_incident(incident_id: int, db: Session = Depends(get_db)):
    """
    Получить инцидент по ID
    """
    db_incident = crud.get_incident(db, incident_id=incident_id)
    if db_incident is None:
        raise HTTPException(status_code=404, detail="Инцидент не найден")
    return db_incident

@app.patch("/incidents/{incident_id}", response_model=schemas.IncidentResponse)
def update_incident_status(
    incident_id: int, 
    incident_update: schemas.IncidentUpdate,
    db: Session = Depends(get_db)
):
    """
    Обновить инцидент (статус или описание)
    """
    db_incident = crud.update_incident(db, incident_id=incident_id, incident_update=incident_update)
    if db_incident is None:
        raise HTTPException(status_code=404, detail="Инцидент не найден")
    return db_incident

@app.put("/incidents/{incident_id}/status", response_model=schemas.IncidentResponse)
def update_incident_status_only(
    incident_id: int, 
    status: schemas.IncidentStatus,
    db: Session = Depends(get_db)
):
    """
    Обновить только статус инцидента
    """
    db_incident = crud.update_incident_status(db, incident_id=incident_id, status=status)
    if db_incident is None:
        raise HTTPException(status_code=404, detail="Инцидент не найден")
    return db_incident

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Incident Tracker API работает"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)