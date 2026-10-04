"""conversacion_externa: referencia seudonimizada del chat del canal (Telegram)

Revision ID: 0005
Revises: 0004
Create Date: 2026-10-04 12:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0005"
down_revision: str | None = "0004"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("conversacion", sa.Column("ref_externa", sa.String(length=64), nullable=True))
    op.create_index(
        op.f("ix_conversacion_ref_externa"), "conversacion", ["ref_externa"], unique=False
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_conversacion_ref_externa"), table_name="conversacion")
    op.drop_column("conversacion", "ref_externa")
