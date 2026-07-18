from app.schemas.pack import (
    AddPackRequest,
    PackChildrenResponse,
    PackRead,
    PackStatusRead,
)
from app.schemas.translation_card import TranslationCardRead
from app.services.base import BaseService


class PackService(BaseService):
    async def open_pack(
        self,
        user_id: int,
        pack_id: int | None = None,
    ) -> PackChildrenResponse | list[PackStatusRead]:
        nodes = await self.uow.packs.get_packs(parent_id=pack_id)

        if nodes[0].has_children:
            return PackChildrenResponse(
                children=[PackRead.model_validate(node.pack) for node in nodes]
            )

        added_pack_ids = await self.uow.packs.get_added_pack_ids(user_id)

        return [
            PackStatusRead(
                id=node.pack.id,
                name=node.pack.name,
                description=node.pack.description,
                parent_id=node.pack.parent_id,
                order=node.pack.order,
                added=node.pack.id in added_pack_ids,
            )
            for node in nodes
        ]

    async def get_cards_by_pack(self, pack_id: int) -> list[TranslationCardRead]:
        cards = await self.uow.packs.get_cards(pack_id)
        return cards

    async def add_pack(
        self,
        pack_id: int,
        data: AddPackRequest,
    ) -> None:
        user_id = data.user_id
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
