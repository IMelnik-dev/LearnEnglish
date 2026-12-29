import sqlalchemy as sa
from alembic import op

revision = "006"
down_revision = "005"


def upgrade() -> None:
    op.add_column("words", sa.Column("solved", sa.Boolean, nullable=False, server_default=sa.false()))
    op.execute("UPDATE words SET solved = true WHERE learned AND first_correct IS NOT NULL")


def downgrade() -> None:
    op.drop_column("words", "solved")
