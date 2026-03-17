from sqlalchemy import func
from sqlalchemy.orm import Session
from app.models.vehicle_model import Veiculo
from app.schemas.vehicle_schemas import VeiculoGetFilter


def buscar_por_id(db: Session, id: int):
    return (
        db.query(Veiculo)
        .filter(
            Veiculo.id == id,
            Veiculo.status == "ativo"
        ).first()
    )

def buscar_por_placa(db: Session, placa: str):
    return (
        db.query(Veiculo)
        .filter(Veiculo.placa == placa)
        .first()
    )

def criar_veiculo(db: Session, data: dict):
    new_vehicle = Veiculo(**data)
    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)
    return  new_vehicle


def atualizar_veiculo(db: Session, existente: Veiculo, dados: dict):
    for campo, valor in dados.items():
        setattr(existente, campo, valor)

    db.commit()
    db.refresh(existente)
    return existente

def atualizar_parcial(db: Session, existente: Veiculo, data: dict):
    for campo, valor in data.items():
        setattr(existente, campo, valor)

    db.commit()
    db.refresh(existente)
    return existente

def soft_delete(db: Session, veiculo: Veiculo):
    veiculo.status = "inativo"
    db.commit()
    return veiculo

def relatorio_por_marca(db: Session):
    return (db.query(Veiculo.marca.label("quantidade"))
        .filter(Veiculo.status == "ativo")
        .group_by(Veiculo.marca)
        .all()
    )

def buscar_com_filtros(db: Session, filters: VeiculoGetFilter):
    query = db.query(Veiculo).filter(Veiculo.status == "ativo")
    if filters.marca:
        query = query.filter(Veiculo.marca == filters.marca)
    if filters.ano:
        query = query.filter(Veiculo.ano == filters.ano)
    if filters.cor:
        query = query.filter(Veiculo.cor == filters.cor)
    if filters.minPreco is not None:
        query = query.filter(Veiculo.preco_usd >= filters.minPreco)
    if filters.maxPreco is not None:
        query = query.filter(Veiculo.preco_usd <= filters.maxPreco)
    if filters.page < 1:
        filters.page = 1
    if filters.limit > 100:
        filters.limit = 100

    offset = (filters.page - 1) * filters.limit
    query = query.offset(offset).limit(filters.limit)
    return query.all()