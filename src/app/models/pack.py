from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class Pack(IdPkMixin, Base):
    """Модель узла дерева паков.

    Представляет элемент иерархии паков, используемой для навигации
    по учебным материалам. Один пак может содержать вложенные паки
    (например, книгу → части или сериал → сезоны → эпизоды) либо
    являться конечным узлом, к которому привязаны карточки для изучения.

    Иерархия строится с помощью self-reference через поле ``parent_id``.
    Корневые элементы дерева имеют ``parent_id = None``.

    Attributes:
        id: Первичный ключ (наследуется от IdPkMixin).
        name: Название пака.
        description: Краткое описание пака.
        order: Порядок отображения среди соседних паков. Используется
            только там, где важна последовательность (например, части книги
            или сезоны сериала). Если порядок не имеет значения, поле равно
            ``None``.
        parent_id: Идентификатор родительского пака. Для корневых
            элементов значение равно ``None``.
    """

    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(255), default="", server_default="")
    order: Mapped[int | None]
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("packs.id"), nullable=True, index=True
    )
