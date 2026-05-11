from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Gestor de Tareas REST API")

class TareaCreate(BaseModel):
    titulo: str
    descripcion: str

# Almacenamiento simulado en memoria
tareas_db: Dict[int, dict] = {}
contador_id = 1

# GET: Listar todos los recursos
@app.get("/tareas")
def obtener_tareas():
    return list(tareas_db.values())

# GET: Obtener un recurso específico
@app.get("/tareas/{id}")
def obtener_tarea(id: int):
    if id not in tareas_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tareas_db[id]

# POST: Crear un nuevo recurso
@app.post("/tareas", status_code=201)
def crear_tarea(tarea: TareaCreate):
    global contador_id
    nueva_tarea = {
        "id": contador_id,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "estado": "pendiente"
    }
    tareas_db[contador_id] = nueva_tarea
    contador_id += 1
    return nueva_tarea

# PUT: Actualizar un recurso existente
@app.put("/tareas/{id}")
def completar_tarea(id: int):
    if id not in tareas_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    tareas_db[id]["estado"] = "completada"
    return tareas_db[id]

# DELETE: Eliminar un recurso
@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    if id not in tareas_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    del tareas_db[id]
    return {"mensaje": f"Tarea {id} eliminada exitosamente"}