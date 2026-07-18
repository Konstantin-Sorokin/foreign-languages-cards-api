from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import IrregularVerb, IrregularVerbGroup


class IrregularVerbRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self) -> list[IrregularVerb]:
        stmt = select(IrregularVerb)

        result = await self.session.scalars(stmt)
        return list(result)

    async def get_by_group(self, group: IrregularVerbGroup) -> list[IrregularVerb]:
        stmt = select(IrregularVerb).where(IrregularVerb.group == group)

        result = await self.session.scalars(stmt)
        return list(result)
