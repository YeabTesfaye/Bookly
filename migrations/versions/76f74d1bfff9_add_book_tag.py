"""add book tag

Revision ID: 76f74d1bfff9
Revises: 924a441e7dd6
Create Date: 2026-04-21 14:08:33.675585

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel



# revision identifiers, used by Alembic.
revision: str = '76f74d1bfff9'
down_revision: Union[str, Sequence[str], None] = '924a441e7dd6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
