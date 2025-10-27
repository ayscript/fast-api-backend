"""add new gender column

Revision ID: 7e17bfb40a39
Revises: 6f7febff3aa5
Create Date: 2025-10-27 11:44:24.056146

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7e17bfb40a39'
down_revision: Union[str, Sequence[str], None] = '6f7febff3aa5'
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
