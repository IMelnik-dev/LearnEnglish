import sqlalchemy as sa
from alembic import op

revision = "003"
down_revision = "002"


def upgrade() -> None:
    op.add_column("words", sa.Column("first_correct", sa.Boolean, nullable=True))


def downgrade() -> None:
    op.drop_column("words", "first_correct")
