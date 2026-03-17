from sqlalchemy.orm import Session
from fastapi import HTTPException
import app.integrations.dolar_api as dolar_api
from app.repositories import vehicle_repository
from app.schemas.vehicle_schemas import (
    VeiculoPost,
    VeiculoPut,
    VeiculoPatch,
    VeiculoGetFilter
)

def listar_veiculos(db: Session, filters: VeiculoGetFilter):
    veiculo = vehicle_repository.buscar_com_filtros(db, filters)
    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veiculo não encontrado"
        )
    return veiculo



def buscar_por_id(db: Session, id: int):
    veiculo = vehicle_repository.buscar_por_id(db, id)
    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veiculo não encontrado"
        )
    return veiculo

def criar_veiculo(db, veiculo: VeiculoPost,):
    existente = vehicle_repository.buscar_por_placa(db, veiculo.placa)
    if existente:
        raise HTTPException(
            status_code=409,
            detail="Placa já cadastrada"
        )
    preco_usd = dolar_api.brl_to_usd(veiculo.preco_brl)
    data = veiculo.model_dump()
    data["preco_usd"] = preco_usd
    data.pop("preco_brl")
    return vehicle_repository.criar_veiculo(db, data)

def atualizar_veiculo(db: Session, id: int, veiculo: VeiculoPut):
    existente = buscar_por_id(db, id)
    preco_usd = dolar_api.brl_to_usd(veiculo.preco_brl)
    data = veiculo.model_dump()
    data["preco_usd"] = preco_usd
    data.pop("preco_brl")
    return vehicle_repository.atualizar_veiculo(db, existente, data)

def atualizar_veiculo_parcial(db: Session, id: int, veiculo: VeiculoPatch):
    existente = buscar_por_id(db, id)
    data = veiculo.model_dump(exclude_unset=True)
    if "preco_brl" in data:
        data["preco_usd"] = dolar_api.brl_to_usd(data["preco_brl"])
        data.pop("preco_brl")
    return vehicle_repository.atualizar_veiculo(db, existente, data)

def remover_veiculo(db: Session, id: int):
    veiculo = buscar_por_id(db, id)
    return vehicle_repository.soft_delete(db, veiculo)

def relatorio_por_marca(db: Session):
    return vehicle_repository.relatorio_por_marca(db)