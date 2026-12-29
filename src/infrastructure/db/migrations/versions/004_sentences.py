import sqlalchemy as sa
from alembic import op

revision = "004"
down_revision = "003"


def upgrade() -> None:
    op.create_table(
        "sentence_attempts",
        sa.Column("russian", sa.Text, primary_key=True),
        sa.Column("first_correct", sa.Boolean, nullable=False),
    )


def downgrade() -> None:
    op.drop_table("sentence_attempts")
