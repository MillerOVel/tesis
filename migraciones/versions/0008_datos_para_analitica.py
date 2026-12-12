"""datos_para_analitica: venta concretada, atención y productos del aviso; clics a WhatsApp

Revision ID: 0008
Revises: 0007
Create Date: 2026-12-11 12:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0008"
down_revision: str | None = "0007"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("aviso", sa.Column("atendido_en", sa.DateTime(timezone=True), nullable=True))
    op.add_column("aviso", sa.Column("resultado_venta", sa.String(length=12), nullable=True))
    op.add_column("aviso", sa.Column("productos", sa.JSON(), nullable=True))
    op.create_table(
        "clic_whatsapp",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("negocio_id", sa.Integer(), nullable=False),
        sa.Column("origen", sa.String(length=20), nullable=False),
        sa.Column("producto_id", sa.Integer(), nullable=True),
        sa.Column("aviso_id", sa.Integer(), nullable=True),
        sa.Column("creado_en", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["aviso_id"], ["aviso.id"]),
        sa.ForeignKeyConstraint(["negocio_id"], ["negocio.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_clic_whatsapp_negocio_id", "clic_whatsapp", ["negocio_id"])


def downgrade() -> None:
    op.drop_index("ix_clic_whatsapp_negocio_id", table_name="clic_whatsapp")
    op.drop_table("clic_whatsapp")
    op.drop_column("aviso", "productos")
    op.drop_column("aviso", "resultado_venta")
    op.drop_column("aviso", "atendido_en")
