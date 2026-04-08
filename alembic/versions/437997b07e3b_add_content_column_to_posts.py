"""add content column to posts

Revision ID: 437997b07e3b
Revises: e32025d3c166
Create Date: 2026-04-05 11:23:40.296250

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '437997b07e3b'
down_revision: Union[str, Sequence[str], None] = 'e32025d3c166'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
