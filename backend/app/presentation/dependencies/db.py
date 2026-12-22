from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.uow import UnitOfWork
from app.infrastructure.database.engine import get_session
from app.infrastructure.uow import SqlAlchemyUnitOfWork


async def get_uow(session: Annotated[AsyncSession, Depends(get_session)]) -> UnitOfWork:
    return SqlAlchemyUnitOfWork(session)


uow_dependency = Annotated[UnitOfWork, Depends(get_uow)]
session_dependency = Annotated[AsyncSession, Depends(get_session)]
