from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from .routers import router as api_router
from fastapi_pagination import add_pagination

app = FastAPI(title="Workout API - Crossfit (Adapted)")

# CORS básico (ajuste conforme necessário)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(api_router, prefix="/api")

@app.on_event("startup")
async def on_startup():
    # Cria tabelas se não existirem
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Handler global de exceção opcional (mas endpoints já tratam IntegrityError localmente)
@app.exception_handler(Exception)
async def generic_exception_handler(request, exc):
    return JSONResponse(status_code=500, content={"detail": str(exc)})

# Registrar paginação
add_pagination(app)
