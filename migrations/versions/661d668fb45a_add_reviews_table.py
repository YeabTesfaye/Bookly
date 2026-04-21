"""add reviews table

Revision ID: 661d668fb45a
Revises: babd02a578f4
Create Date: 2026-04-21 11:04:53.371028

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel



# revision identifiers, used by Alembic.
revision: str = '661d668fb45a'
down_revision: Union[str, Sequence[str], None] = 'babd02a578f4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
