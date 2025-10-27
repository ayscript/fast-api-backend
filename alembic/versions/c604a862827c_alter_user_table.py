"""alter user table

Revision ID: c604a862827c
Revises: 
Create Date: 2025-10-23 11:18:52.391467

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c604a862827c'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE users
        ADD COLUMN userType VARCHAR(100) DEFAULT = 'student'
               """)
    pass


def downgrade() -> None:
    op.execute("""
        ALTER TABLE users
        DROP COLUMN userType               
""")
    pass
