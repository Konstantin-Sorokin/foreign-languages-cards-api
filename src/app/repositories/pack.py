from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Pack, TranslationCard, UserPack


class PackRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_packs(
        self,
        parent_id: int | None = None,
    ) -> list[Pack]:
        """Get packs filtered by parent, or root packs if parent_id is None."""
        stmt = select(Pack)

        if parent_id is None:
            stmt = stmt.where(Pack.parent_id.is_(None))  # type: ignore[attr-defined]
        else:
            stmt = stmt.where(Pack.parent_id == parent_id)  # type: ignore[comparison-overlap]

        result = await self._session.scalars(stmt)

        return list(result)

    async def get_all(self) -> list[Pack]:
        stmt = select(Pack).order_by(Pack.id)

        result = await self._session.execute(stmt)
        return list(result.scalars().all())

    async def get_added_pack_ids(
        self,
        user_id: int,
    ) -> set[int]:
        """Get IDs of packs the user has added to their collection."""
        stmt = select(UserPack.pack_id).where(UserPack.user_id == user_id)

        result = await self._session.scalars(stmt)

        return set(result.all())

    async def get_cards(self, pack_id: int) -> list[TranslationCard]:
        stmt = select(TranslationCard).where(TranslationCard.pack_id == pack_id)

        result = await self._session.scalars(stmt)
        return list(result)

    async def get_card_ids(
        self,
        pack_id: int,
    ) -> list[int]:
        stmt = select(TranslationCard.id).where(TranslationCard.pack_id == pack_id)

        result = await self._session.scalars(stmt)
        return list(result)

    async def is_pack_added(
        self,
        user_id: int,
        pack_id: int,
    ) -> bool:
        """Check if the user has already added the pack."""
        stmt = select(
            exists().where(
                UserPack.user_id == user_id,
                UserPack.pack_id == pack_id,
            )
        )

        return bool(await self._session.scalar(stmt))

    async def add_user_pack(
        self,
        user_id: int,
        pack_id: int,
    ) -> None:
        self._session.add(
            UserPack(
                user_id=user_id,
                pack_id=pack_id,
            )
        )

    async def get_by_id(
        self,
        pack_id: int,
    ) -> Pack | None:
        return await self._session.get(Pack, pack_id)  # type: ignore[return-value]
