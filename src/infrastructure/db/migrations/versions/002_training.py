import sqlalchemy as sa
from alembic import op

revision = "002"
down_revision = "001"


def upgrade() -> None:
    op.add_column("words", sa.Column("level", sa.String(2), nullable=False, server_default="A1"))
    op.add_column("words", sa.Column("learned", sa.Boolean, nullable=False, server_default=sa.false()))
    op.create_index("ix_words_level_learned", "words", ["level", "learned"])


def downgrade() -> None:
    op.drop_index("ix_words_level_learned", table_name="words")
    op.drop_column("words", "learned")
    op.drop_column("words", "level")
