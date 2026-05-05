"""add description to products

Revision ID: 20260505_02
Revises: 20260505_01
Create Date: 2026-05-05

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "20260505_02"
down_revision: Union[str, Sequence[str], None] = "20260505_01"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "products",
        sa.Column(
            "description",
            sa.String(length=500),
            nullable=False,
            server_default="Description is not provided",
        ),
    )


def downgrade() -> None:
    op.drop_column("products", "description")
