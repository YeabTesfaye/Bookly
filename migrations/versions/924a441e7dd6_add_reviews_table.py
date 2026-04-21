"""add reviews table

Revision ID: 924a441e7dd6
Revises: 661d668fb45a
Create Date: 2026-04-21 11:06:15.015632

"""
from typing import Sequence, Union
import sqlalchemy.dialects.postgresql as pg

from alembic import op
import sqlalchemy as sa
import sqlmodel



# revision identifiers, used by Alembic.
revision: str = '924a441e7dd6'
down_revision: Union[str, Sequence[str], None] = '661d668fb45a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "reviews",
        sa.Column("uid", pg.UUID(), nullable=False),
        sa.Column("rating", sa.Integer(), nullable=False),
        sa.Column("review_text", sa.VARCHAR(), nullable=False),
        sa.Column("user_uid", sa.Uuid(), nullable=True),
        sa.Column("book_uid", sa.Uuid(), nullable=True),
        sa.Column("created_at", sa.TIMESTAMP(), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.TIMESTAMP(), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["user_uid"], ["users.uid"], name="reviews_user_uid_fkey"),
        sa.ForeignKeyConstraint(["book_uid"], ["books.uid"], name="reviews_book_uid_fkey"),
        sa.PrimaryKeyConstraint("uid"),
    )


def downgrade() -> None:
    op.drop_table("reviews")