from sqlalchemy import select

from app.models import Pack
from app.services.base import BaseService
from app.utils.card_types import CardType


class PackService(BaseService):
    """Сервис для работы с паками карточек.

    Предоставляет методы для создания, получения и управления паками.
    """
    async def create_pack(
        self,
        name: str,
        description: str,
        card_type: CardType,
    ) -> Pack:
        """Создать новый пак карточек.

        Args:
            name: Название пака.
            description: Описание пака.
            card_type: Тип карточек в паке (CardType enum).

        Returns:
            Pack: Созданная упаковка с присвоенным ID.
        """
        pack = Pack(name=name, description=description, card_type=card_type)
        self.session.add(pack)
        await self.session.commit()
        return pack

    async def get_pack_by_id(self, pack_id: int) -> Pack | None:
        """Получить пак по его уникальному идентификатору.

        Args:
            pack_id: Уникальный идентификатор пака.

        Returns:
            Pack | None: Объект пака, если найден, иначе None.
        """
        stmt = select(Pack).where(Pack.id == pack_id)
        return await self.session.scalar(stmt)

    async def get_all_packs(self) -> list[Pack]:
        """Получить список всех паков.

        Returns:
            list[Pack]: Список всех паков, существующих в БД.
        """
        result = await self.session.execute(select(Pack))
        return list(result.scalars())
