from app.models import Pack
from app.models.pack import PackKind
from app.schemas.pack import PackListResponse, PackRead
from app.schemas.translation_card import TranslationCardRead
from app.services.base import BaseService


class PackService(BaseService):
    async def open_pack(
        self,
        user_id: int | None = None,
        pack_id: int | None = None,
    ) -> PackListResponse:
        """Navigate the pack hierarchy and return child packs with user's added status."""
        if pack_id is None:
            return await self._get_root_packs()

        current_pack = await self.uow.packs.get_by_id(pack_id=pack_id)
        if current_pack is None:
            return PackListResponse(packs=[])

        child_packs = await self._get_packs(pack_id=current_pack.id)
        if not child_packs:
            return PackListResponse(packs=[])

        if child_packs[0].kind == PackKind.CATEGORY:
            return PackListResponse(
                packs=[PackRead.model_validate(pack) for pack in child_packs]
            )

        added_pack_ids = await self.uow.packs.get_added_pack_ids(user_id=user_id)

        return PackListResponse(
            packs=[
                PackRead(
                    id=pack.id,
                    name=pack.name,
                    parent_id=pack.parent_id,
                    order=pack.order,
                    content_type=pack.content_type,
                    year=pack.year,
                    kind=pack.kind,
                    added=pack.id in added_pack_ids,
                )
                for pack in child_packs
            ]
        )

    async def get_all(self) -> PackListResponse:
        packs = await self.uow.packs.get_all()
        return PackListResponse(packs=[PackRead.model_validate(pack) for pack in packs])

    async def get_cards_by_pack(self, pack_id: int) -> list[TranslationCardRead]:
        cards = await self.uow.packs.get_cards(pack_id)
        return cards

    async def add_pack(
        self,
        pack_id: int,
        user_id: int,
    ) -> None:
        """Add a pack to the user's collection and initialize progress for its cards."""
        async with self.uow:
            if await self.uow.packs.is_pack_added(user_id, pack_id):
                return

            card_ids = await self.uow.packs.get_card_ids(pack_id)

            await self.uow.progress.create_for_cards(
                user_id=user_id,
                card_ids=card_ids,
            )

            await self.uow.packs.add_user_pack(
                user_id=user_id,
                pack_id=pack_id,
            )

    async def _get_root_packs(self) -> PackListResponse:
        root_packs = await self.uow.packs.get_packs(parent_id=None)
        return PackListResponse(
            packs=[PackRead.model_validate(pack) for pack in root_packs]
        )

    async def _get_packs(self, pack_id: int) -> list[Pack]:
        return await self.uow.packs.get_packs(parent_id=pack_id)
