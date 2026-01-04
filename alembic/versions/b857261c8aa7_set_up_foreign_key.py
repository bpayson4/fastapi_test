"""set up foreign key

Revision ID: b857261c8aa7
Revises: ab1c80a2c764
Create Date: 2026-01-03 13:36:22.650219

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b857261c8aa7'
down_revision: Union[str, Sequence[str], None] = 'ab1c80a2c764'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('posts_users_fk', source_table="posts", referent_table="users", 
                          local_cols=['owner_id'], remote_cols=['id'], ondelete="Cascade")
    pass


def downgrade() -> None:
    op.drop_constraint('posts_user_fk', table_name="posts")
    op.drop_column('posts', 'owner_id')
    pass
