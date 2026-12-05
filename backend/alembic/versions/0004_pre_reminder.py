"""Aviso prévio "faltam 2 dias para sua prova de vida"

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-05 10:00:00

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

import app.core.db

revision: str = "0004"
down_revision: Union[str, None] = "0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("watches", sa.Column("pre_reminded_at", app.core.db.UTCDateTime(timezone=True), nullable=True))
    op.drop_constraint("ck_deliveries_kind", "deliveries", type_="check")
    op.create_check_constraint("ck_deliveries_kind", "deliveries", "kind IN ('UPCOMING','REMINDER','ALERT','ACK','RESOLVED','INVITE')")


def downgrade() -> None:
    op.execute("DELETE FROM deliveries WHERE kind = 'UPCOMING'")
    op.drop_constraint("ck_deliveries_kind", "deliveries", type_="check")
    op.create_check_constraint("ck_deliveries_kind", "deliveries", "kind IN ('REMINDER','ALERT','ACK','RESOLVED','INVITE')")
    op.drop_column("watches", "pre_reminded_at")
