import random
from collections import defaultdict

from app.core import settings
from app.models import IrregularVerb, IrregularVerbGroup
from app.schemas.irregular_verb import IrregularVerbRead
from app.services.base import BaseService


class IrregularVerbService(BaseService):
    async def get_random(
        self, limit_by_group: int = settings.iv.limit_by_group
    ) -> list[IrregularVerbRead]:
        verbs = await self.uow.irregular_verbs.get_all()
        random.shuffle(verbs)

        groups: dict[IrregularVerbGroup, list[IrregularVerb]] = defaultdict(list)

        for verb in verbs:
            groups[verb.group].append(verb)

        result: list[IrregularVerb] = []
        for group in IrregularVerbGroup:
            result.extend(groups[group][:limit_by_group])

        random.shuffle(result)

        return [IrregularVerbRead.model_validate(v) for v in result]

    async def get_by_group(self, group: IrregularVerbGroup) -> list[IrregularVerbRead]:
        verbs = await self.uow.irregular_verbs.get_by_group(group)
        random.shuffle(verbs)

        return [IrregularVerbRead.model_validate(v) for v in verbs]
