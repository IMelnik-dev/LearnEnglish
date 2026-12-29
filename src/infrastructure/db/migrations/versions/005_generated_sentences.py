import sqlalchemy as sa
from alembic import op

revision = "005"
down_revision = "004"


def upgrade() -> None:
    op.create_table(
        "generated_sentences",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("level", sa.String(2), nullable=False, index=True),
        sa.Column("russian", sa.Text, nullable=False, unique=True),
        sa.Column("english", sa.Text, nullable=False),
        sa.Column("hint", sa.Text, nullable=False),
    )


def downgrade() -> None:
    op.drop_table("generated_sentences")
