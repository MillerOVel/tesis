"""cuentas: usuario por negocio y sesiones del panel

Revision ID: 0004
Revises: 0003
Create Date: 2026-10-04 10:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0004"
down_revision: str | None = "0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "usuario",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("negocio_id", sa.Integer(), nullable=False),
        sa.Column("usuario", sa.String(length=60), nullable=False),
        sa.Column("clave_hash", sa.String(length=255), nullable=False),
        sa.Column("creado_en", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["negocio_id"], ["negocio.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("negocio_id"),
        sa.UniqueConstraint("usuario"),
    )
    op.create_table(
        "sesion_panel",
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column("usuario_id", sa.Integer(), nullable=False),
        sa.Column("csrf", sa.String(length=64), nullable=False),
        sa.Column("creada_en", sa.DateTime(timezone=True), nullable=False),
        sa.Column("expira_en", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["usuario_id"], ["usuario.id"]),
        sa.PrimaryKeyConstraint("token_hash"),
    )
    op.create_index(
        op.f("ix_sesion_panel_usuario_id"), "sesion_panel", ["usuario_id"], unique=False
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_sesion_panel_usuario_id"), table_name="sesion_panel")
    op.drop_table("sesion_panel")
    op.drop_table("usuario")
