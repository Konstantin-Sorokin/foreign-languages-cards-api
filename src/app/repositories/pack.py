from dataclasses import dataclass

from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import aliased

from app.models import Pack, TranslationCard, UserPack

ChildPack = aliased(Pack)


@dataclass(slots=True)
class PackNode:
    pack: Pack
    has_children: bool


class PackRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_packs(
        self,
        parent_id: int | None = None,
    ) -> list[PackNode]:
        has_children_expr = select(1).where(ChildPack.parent_id == Pack.id).exists()  # type: ignore[comparison-overlap]

        stmt = select(
            Pack,
            has_children_expr.label("has_children"),
        )

        if parent_id is None:
            stmt = stmt.where(Pack.parent_id.is_(None))  # type: ignore[attr-defined]
        else:
            stmt = stmt.where(Pack.parent_id == parent_id)  # type: ignore[comparison-overlap]

        rows = (await self.session.execute(stmt)).all()

        return [
            PackNode(pack=pack, has_children=has_children)
            for pack, has_children in rows
        ]

    async def get_added_pack_ids(
        self,
        user_id: int,
    ) -> set[int]:
        stmt = select(UserPack.pack_id).where(UserPack.user_id == user_id)

        result = await self.session.scalars(stmt)
        return set(result)

    async def get_cards_by_pack(self, pack_id: int) -> list[TranslationCard]:
        stmt = select(TranslationCard).where(TranslationCard.pack_id == pack_id)

        result = await self.session.scalars(stmt)
        return list(result)

    async def get_card_ids(
        self,
        pack_id: int,
    ) -> list[int]:
        stmt = select(TranslationCard.id).where(TranslationCard.pack_id == pack_id)

        result = await self.session.scalars(stmt)
        return list(result)

    async def is_pack_added(
        self,
        user_id: int,
        pack_id: int,
    ) -> bool:
        stmt = select(
            exists().where(
                UserPack.user_id == user_id,
                UserPack.pack_id == pack_id,
            )
        )

        return bool(await self.session.scalar(stmt))

    async def add_user_pack(
        self,
        user_id: int,
        pack_id: int,
    ) -> None:
        self.session.add(
            UserPack(
                user_id=user_id,
                pack_id=pack_id,
            )
        )
