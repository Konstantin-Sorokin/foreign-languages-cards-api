"""replace default example in TranslationCard

Revision ID: 640a7621a5de
Revises: f5d47389bed4
Create Date: 2026-07-21 12:00:56.181706

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '640a7621a5de'
down_revision: Union[str, Sequence[str], None] = 'f5d47389bed4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "translation_cards",
        "example",
        existing_type=sa.VARCHAR(length=255),
        nullable=True,
        server_default=None,
    )

    op.alter_column(
        "translation_cards",
        "example_translation",
        existing_type=sa.VARCHAR(length=255),
        nullable=True,
        server_default=None,
    )

    op.execute("""
        UPDATE translation_cards
        SET
            example = NULLIF(example, ''),
            example_translation = NULLIF(example_translation, '')
    """)


def downgrade() -> None:
    """Downgrade schema."""
    # Сначала возвращаем NULL в пустые строки,
    # иначе NOT NULL не применится
    op.execute("""
        UPDATE translation_cards
        SET
            example = '',
            example_translation = ''
        WHERE example IS NULL
           OR example_translation IS NULL
    """)

    op.alter_column(
        "translation_cards",
        "example_translation",
        existing_type=sa.VARCHAR(length=255),
        nullable=False,
        server_default=sa.text("''::character varying"),
    )

    op.alter_column(
        "translation_cards",
        "example",
        existing_type=sa.VARCHAR(length=255),
        nullable=False,
        server_default=sa.text("''::character varying"),
    )
