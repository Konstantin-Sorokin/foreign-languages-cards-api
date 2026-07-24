"""remove description field and add content_type field

Revision ID: 8e8f33a0bac2
Revises: d5bc7f3610e6
Create Date: 2026-07-22 11:28:45.326626

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8e8f33a0bac2'
down_revision: Union[str, Sequence[str], None] = 'd5bc7f3610e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

content_type_enum = sa.Enum(
    "MOVIE",
    "SERIES",
    "BOOK",
    "STUDY",
    name="contenttype",
)

def upgrade() -> None:
    content_type_enum.create(op.get_bind(), checkfirst=True)

    op.add_column(
        "packs",
        sa.Column(
            "content_type",
            content_type_enum,
            nullable=True,
        ),
    )

    op.drop_column("packs", "description")

def downgrade() -> None:
    op.drop_column("packs", "content_type")

    content_type_enum.drop(
        op.get_bind(),
        checkfirst=True,
    )

    op.add_column(
        "packs",
        sa.Column(
            "description",
            sa.VARCHAR(length=255),
            nullable=False,
        ),
    )
