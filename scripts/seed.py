import asyncio
import json
import sys
from pathlib import Path

from sqlalchemy import select

from app.models import IrregularVerbCard, Pack
from app.utils.db_helper import db_helper

DATA_DIR = Path(__file__).resolve().parent / "data"

PACKS_CONFIG = [
    {
        "id": 1,
        "name": "Неизменяемые",
        "description": "Все 3 формы одинаковые (cut-cut-cut)",
        "card_type": "irregular_verb",
    },
    {
        "id": 2,
        "name": "T-D",
        "description": "Прошедшее = основа + t/d (keep-kept-kept)",
        "card_type": "irregular_verb",
    },
    {
        "id": 3,
        "name": "Гласные",
        "description": "Смена корневой гласной (sing-sang-sung)",
        "card_type": "irregular_verb",
    },
    {
        "id": 4,
        "name": "Сложные",
        "description": "Нет логики — нужно запомнить (go-went-gone)",
        "card_type": "irregular_verb",
    },
]


async def seed_packs():
    print("Создаю/проверяю паки...")
    async with db_helper.session_factory() as s:
        for p in PACKS_CONFIG:
            exists = await s.execute(select(Pack).where(Pack.id == p["id"]))
            if not exists.scalar_one_or_none():
                s.add(Pack(**p))
        await s.commit()
    print("✅ Паки готовы")


async def seed_verbs():
    json_path = DATA_DIR / "irregular_verbs.json"
    if not json_path.exists():
        raise FileNotFoundError(f"❌ Не найден {json_path}")

    with open(json_path, encoding="utf-8") as f:
        verbs = json.load(f)

    print("Загружаю карточки...")
    async with db_helper.session_factory() as s:
        added = 0
        for v in verbs:
            exists = await s.execute(
                select(IrregularVerbCard).where(IrregularVerbCard.v_1 == v["v_1"])
            )
            if not exists.scalar_one_or_none():
                s.add(IrregularVerbCard(**v))
                added += 1
        await s.commit()
    print(f"✅ Добавлено {added} глаголов")


async def seed_all():
    await seed_packs()
    await seed_verbs()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    runners = {"packs": seed_packs, "verbs": seed_verbs, "all": seed_all}
    if cmd not in runners:
        print(f"❌ Доступные команды: {', '.join(runners.keys())}")
        sys.exit(1)

    print(f"🚀 Запуск: {cmd}")
    asyncio.run(runners[cmd]())
