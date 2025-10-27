"""add gender column

Revision ID: 6f7febff3aa5
Revises: c604a862827c
Create Date: 2025-10-27 11:32:14.361478

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6f7febff3aa5'
down_revision: Union[str, Sequence[str], None] = 'c604a862827c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""    
    ALTER TABLE users
    ADD COLUMN gender ENUM('male', 'female')
    """)
    pass


def downgrade() -> None:
    op.execute("""
     ALTER TABLE users
        DROP COLUMN gender
    """)
    pass
