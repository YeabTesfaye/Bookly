"""fix_timestamps_server_default

Revision ID: babd02a578f4
Revises: 8f54d7e0054a
Create Date: 2026-04-21 10:11:10.967330

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel



# revision identifiers, used by Alembic.
revision: str = 'babd02a578f4'
down_revision: Union[str, Sequence[str], None] = '8f54d7e0054a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
