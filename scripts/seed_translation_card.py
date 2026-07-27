import asyncio
import json

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db_helper import db_helper
from app.models import TranslationCard


async def seed(session: AsyncSession):
    """Seed translation cards from a JSON file."""
    pack_id = 15
    file = "scripts/data/part2.json"

    with open(file, encoding="utf-8") as f:
        cards = json.load(f)

    stmt = (
        insert(TranslationCard)
        .values(
            [
                {
                    "original": card["original"],
                    "translation": card["translation"],
                    "example": card.get("example", ""),
                    "example_translation": card.get("example_translation", ""),
                    "pack_id": pack_id,
                }
                for card in cards
            ]
        )
        .on_conflict_do_nothing()
    )

    await session.execute(stmt)


async def main():
    async with db_helper.session_factory() as session:
        await seed(session)
        await session.commit()


if __name__ == "__main__":
    asyncio.run(main())
