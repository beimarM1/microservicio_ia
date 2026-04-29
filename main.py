from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from schemas import WorkflowGenerationRequest, WorkflowDefinitionSchema
from services.ai_service import AIService

app = FastAPI(title="Servicio de IA - Motor de Flujos Inteligentes")

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ai_service = AIService()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def read_root():
    return {"message": "AI Service is running"}


@app.post("/ai/generate-workflow", response_model=WorkflowDefinitionSchema)
async def generate_workflow(request: WorkflowGenerationRequest):
    """
    Endpoint que recibe una descripción en lenguaje natural y retorna
    una estructura de workflow válida para el backend core.
    """
    try:
        if not request.description.strip():
            raise HTTPException(
                status_code=400, detail="La descripción no puede estar vacía"
            )

        workflow = await ai_service.generate_workflow(request.description)
        return workflow
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai/chat")
async def chat(request: ChatRequest):
    """
    Endpoint para el asistente virtual.
    """
    try:
        msg = request.message.lower()
        reply = "Entendido, estoy procesando tu solicitud sobre flujos y trámites."
        
        if "retraso" in msg or "lento" in msg:
            reply = "Puedo analizar los cuellos de botella en el tablero de control si eres Administrador de Políticas. Generalmente los retrasos ocurren en los nodos de aprobación."
        elif "iniciar" in msg or "nuevo trámite" in msg:
            reply = "Para iniciar un nuevo trámite, puedes ir a la sección 'Mis Trámites' y presionar el botón 'Nuevo Trámite'."
        elif "bandeja" in msg or "tarea" in msg:
            reply = "Tu bandeja de tareas se actualiza en tiempo real. Puedes hacer clic en 'Completar' en cualquier tarea pendiente para avanzar el flujo."
            
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
 