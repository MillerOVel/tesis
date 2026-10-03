import os

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker

URL_POR_DEFECTO = "postgresql+psycopg://vende:vende@localhost:5432/vende"


def url_base_datos() -> str:
    return os.environ.get("DATABASE_URL", URL_POR_DEFECTO)


def crear_motor(url: str | None = None) -> Engine:
    return create_engine(url or url_base_datos(), pool_pre_ping=True)


def crear_fabrica_sesiones(motor: Engine) -> sessionmaker:
    return sessionmaker(bind=motor, expire_on_commit=False)
