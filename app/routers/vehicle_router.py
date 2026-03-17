from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.services import vehicle_service
from app.security.auth import get_current_user, get_admin_user
from app.schemas.vehicle_schemas import (
    VeiculoPost,
    VeiculoPut,
    VeiculoPatch,
    VeiculoGet,
    VeiculoGetFilter,
    VeiculoGetRelatorio
)
router = APIRouter(prefix="/veiculos", tags=["Veiculos"])

@router.get("", response_model=list[VeiculoGet])
def get_veiculos(filters: VeiculoGetFilter = Depends(),
                 db: Session = Depends(get_db), user = Depends(get_current_user)):
    return vehicle_service.listar_veiculos(db, filters)


@router.get("/relatorios/por-marca", response_model=list[VeiculoGetRelatorio])
def relatorio_por_marca(
    db: Session = Depends(get_db), user = Depends(get_current_user)):
    return vehicle_service.relatorio_por_marca(db)

@router.get("/{id}", response_model=VeiculoGet)
def buscar_veiculo(
    id: int,
    db: Session = Depends(get_db), user = Depends(get_current_user)):
    return  vehicle_service.buscar_por_id(db, id)

@router.post("", response_model=VeiculoGet, status_code=201)
def post_veiculo(
    veiculo: VeiculoPost,
    db: Session = Depends(get_db), user = Depends(get_admin_user)):
    return vehicle_service.criar_veiculo(db, veiculo)

@router.put("/{id}", response_model=VeiculoGet)
def put_veiculo(
    id: int,
    veiculo: VeiculoPut,
    db: Session = Depends(get_db), user = Depends(get_admin_user)):
    return vehicle_service.atualizar_veiculo(db, id, veiculo)

@router.patch("/{id}", response_model=VeiculoGet)
def patch_parcial(
    id: int,
    veiculo: VeiculoPatch,
    db: Session = Depends(get_db), user = Depends(get_admin_user)):
    return vehicle_service.atualizar_veiculo_parcial(db, id, veiculo)

@router.delete("/{id}", status_code=204)
def delete_veiculo(
    id: int,
    db: Session = Depends(get_db), user = Depends(get_admin_user)):
    return vehicle_service.remover_veiculo(db, id)

