import sqlalchemy as sa
from alembic import op

revision = "001"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "words",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("russian", sa.String(64), nullable=False, unique=True),
        sa.Column("english", sa.String(64), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("words")
