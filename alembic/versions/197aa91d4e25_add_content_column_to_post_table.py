"""add content column to post table

Revision ID: 197aa91d4e25
Revises: 12dab5dbd168
Create Date: 2026-01-03 13:22:13.223603

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '197aa91d4e25'
down_revision: Union[str, Sequence[str], None] = '12dab5dbd168'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass
