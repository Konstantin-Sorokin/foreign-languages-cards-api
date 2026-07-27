from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import (
    IrregularVerbRepository,
    PackRepository,
    ProgressRepository,
    TranslationCardRepository,
    UserRepository,
)


class UnitOfWork:
    def __init__(self, session: AsyncSession):
        self.session = session

        self.irregular_verbs = IrregularVerbRepository(session)
        self.packs = PackRepository(session)
        self.progress = ProgressRepository(session)
        self.translation_cards = TranslationCardRepository(session)
        self.users = UserRepository(session)

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()

    async def __aenter__(self) -> "UnitOfWork":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        """Commit or rollback the transaction and close the session."""
        try:
            if exc_type is None:
                await self.commit()
            else:
                await self.rollback()
        finally:
            await self.session.close()
