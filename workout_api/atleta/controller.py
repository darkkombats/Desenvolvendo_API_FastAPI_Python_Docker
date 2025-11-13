from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from fastapi_pagination.ext.async_sqlalchemy import paginate
from fastapi_pagination import LimitOffsetPage

from ..database import get_session
from .models import Atleta
from .schemas import AtletaCreate, AtletaRead, AtletaShort

router = APIRouter()

@router.post("/", response_model=AtletaRead, status_code=status.HTTP_201_CREATED)
async def create_atleta(payload: AtletaCreate, session: AsyncSession = Depends(get_session)):
    atleta = Atleta(
        nome=payload.nome,
        cpf=payload.cpf,
        centro_treinamento=payload.centro_treinamento,
        categoria=payload.categoria,
    )
    session.add(atleta)
    try:
        await session.commit()
        await session.refresh(atleta)
    except IntegrityError:
        await session.rollback()
        # Mensagem e status_code conforme solicitado
        return JSONResponse(
            status_code=303,
            content={"detail": f"Já existe um atleta cadastrado com o cpf: {payload.cpf}"},
        )
    return atleta

@router.get("/", response_model=LimitOffsetPage[AtletaShort])
async def get_atletas(
    nome: Optional[str] = None,
    cpf: Optional[str] = None,
    session: AsyncSession = Depends(get_session),
):
    query = select(Atleta)
    if nome:
        query = query.where(Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        query = query.where(Atleta.cpf == cpf)
    page = await paginate(session, query)
    return page

@router.get("/{athlete_id}", response_model=AtletaRead)
async def get_atleta(athlete_id: int, session: AsyncSession = Depends(get_session)):
    atleta = await session.get(Atleta, athlete_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")
    return atleta

@router.put("/{athlete_id}", response_model=AtletaRead)
async def update_atleta(athlete_id: int, payload: AtletaCreate, session: AsyncSession = Depends(get_session)):
    atleta = await session.get(Atleta, athlete_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")
    atleta.nome = payload.nome
    atleta.cpf = payload.cpf
    atleta.centro_treinamento = payload.centro_treinamento
    atleta.categoria = payload.categoria
    try:
        await session.commit()
        await session.refresh(atleta)
    except IntegrityError:
        await session.rollback()
        return JSONResponse(
            status_code=303,
            content={"detail": f"Já existe um atleta cadastrado com o cpf: {payload.cpf}"},
        )
    return atleta

@router.delete("/{athlete_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_atleta(athlete_id: int, session: AsyncSession = Depends(get_session)):
    atleta = await session.get(Atleta, athlete_id)
    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")
    await session.delete(atleta)
    await session.commit()
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)
