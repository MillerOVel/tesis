"""derivacion_al_dueno: avisos al dueño, WhatsApp del negocio y vínculo con Telegram

Revision ID: 0006
Revises: 0005
Create Date: 2026-11-30 12:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0006"
down_revision: str | None = "0005"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("negocio", sa.Column("whatsapp", sa.String(length=15), nullable=True))
    op.add_column("negocio", sa.Column("telegram_dueno", sa.String(length=32), nullable=True))
    op.add_column("negocio", sa.Column("vinculo_hash", sa.String(length=64), nullable=True))
    op.add_column("negocio", sa.Column("vinculo_expira", sa.DateTime(timezone=True), nullable=True))
    op.add_column(
        "registro_respuesta", sa.Column("derivacion", sa.String(length=20), nullable=True)
    )
    op.create_table(
        "aviso",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("negocio_id", sa.Integer(), nullable=False),
        sa.Column("conversacion_id", sa.String(length=36), nullable=False),
        sa.Column("motivo", sa.String(length=20), nullable=False),
        sa.Column("resumen", sa.Text(), nullable=False),
        sa.Column("codigo", sa.String(length=8), nullable=False),
        sa.Column("canal", sa.String(length=20), nullable=False),
        sa.Column("estado", sa.String(length=12), nullable=False),
        sa.Column("creado_en", sa.DateTime(timezone=True), nullable=False),
        sa.Column("actualizado_en", sa.DateTime(timezone=True), nullable=False),
        sa.Column("enviado_en", sa.DateTime(timezone=True), nullable=True),
        sa.Column("detalle_envio", sa.String(length=200), nullable=True),
        sa.ForeignKeyConstraint(["conversacion_id"], ["conversacion.id"]),
        sa.ForeignKeyConstraint(["negocio_id"], ["negocio.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_aviso_negocio_id"), "aviso", ["negocio_id"], unique=False)
    op.create_index(op.f("ix_aviso_conversacion_id"), "aviso", ["conversacion_id"], unique=False)
    op.create_index(op.f("ix_aviso_estado"), "aviso", ["estado"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_aviso_estado"), table_name="aviso")
    op.drop_index(op.f("ix_aviso_conversacion_id"), table_name="aviso")
    op.drop_index(op.f("ix_aviso_negocio_id"), table_name="aviso")
    op.drop_table("aviso")
    op.drop_column("registro_respuesta", "derivacion")
    op.drop_column("negocio", "vinculo_expira")
    op.drop_column("negocio", "vinculo_hash")
    op.drop_column("negocio", "telegram_dueno")
    op.drop_column("negocio", "whatsapp")
