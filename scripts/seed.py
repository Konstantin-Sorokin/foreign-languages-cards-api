import asyncio
import json
from pathlib import Path

from sqlalchemy.dialects.postgresql import insert

from app.core.db_helper import db_helper
from app.models import IrregularVerb

DATA_FILE = Path("scripts/data/irregular_verbs.json")


async def seed_irregular_verbs() -> None:
    """Seed irregular verbs from a JSON file, skipping existing entries."""
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    verbs = [
        {
            "infinitive": item["infinitive"]["verb"],
            "infinitive_example": item["infinitive"]["example"],
            "infinitive_example_translation": item["infinitive"]["example_translation"],
            "past_simple": item["past_simple"]["verb"],
            "past_simple_example": item["past_simple"]["example"],
            "past_simple_example_translation": item["past_simple"][
                "example_translation"
            ],
            "past_participle": item["past_participle"]["verb"],
            "past_participle_example": item["past_participle"]["example"],
            "past_participle_example_translation": item["past_participle"][
                "example_translation"
            ],
            "translation": item["translation"],
            "group": item["group"],
        }
        for item in data
    ]

    async with db_helper.session_factory() as session:
        stmt = (
            insert(IrregularVerb)
            .values(verbs)
            .on_conflict_do_nothing(
                index_elements=["infinitive"],
            )
        )

        await session.execute(stmt)
        await session.commit()

    print(f"Processed {len(verbs)} irregular verbs.")


if __name__ == "__main__":
    asyncio.run(seed_irregular_verbs())
