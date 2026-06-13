from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import and_

from app.database.database import get_async_session
from app.models.meetings import Meetings 
from app.crud.meetings import meeting_crud

from app.schemas.meetings import (
    MeetingCreateSchema,
    MeetingUpdateSchema,
    MeetingResponseSchema,
    MeetingListResponseSchema,
    MeetingFilters,
)

from app.utils.responses import (
    success_response,
    not_found_response,
    conflict_response,
)


class MeetingRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = meeting_crud

        self.router.add_api_route(
            "/",
            self.create_meeting,
            methods=["POST"],
            status_code=status.HTTP_201_CREATED,
            response_model=MeetingResponseSchema,
        )

        self.router.add_api_route(
            "/",
            self.get_meetings,
            methods=["GET"],
            response_model=MeetingListResponseSchema,
        )

        self.router.add_api_route(
            "/{meeting_id}",
            self.get_meeting,
            methods=["GET"],
            response_model=MeetingResponseSchema,
        )

        self.router.add_api_route(
            "/{meeting_id}",
            self.update_meeting,
            methods=["PUT"],
            response_model=MeetingResponseSchema,
        )

        self.router.add_api_route(
            "/{meeting_id}",
            self.delete_meeting,
            methods=["DELETE"],
            response_model=MeetingResponseSchema,
        )

    
    async def create_meeting(
        self,
        data: MeetingCreateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        meeting = await self.crud.create(db=db, obj_in=data)

        return success_response(
            "Meeting created successfully",
            data=meeting,
        )

    
    async def get_meetings(
        self,
        filters: MeetingFilters = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        query_filters = []

        if filters.title:
            query_filters.append(Meetings.title.ilike(f"%{filters.title}%"))

        if filters.platform:
            query_filters.append(Meetings.platform == filters.platform)

        if filters.status:
            query_filters.append(Meetings.status == filters.status)

        if filters.created_by_id:
            query_filters.append(Meetings.created_by_id == filters.created_by_id)

        meetings = await self.crud.get_multi(
            db=db,
            query_filters=query_filters,
            **filters.model_dump(exclude_none=True),
        )

        return success_response(
            "Meetings fetched successfully",
            data=meetings,
        )

    
    async def get_meeting(
        self,
        meeting_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        meeting = await self.crud.get(db=db, uuid=meeting_id)

        if not meeting:
            return not_found_response("Meeting not found")

        return success_response(
            "Meeting fetched successfully",
            data=meeting,
        )

    
    async def update_meeting(
        self,
        meeting_id: str,
        data: MeetingUpdateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        meeting = await self.crud.get(db=db, uuid=meeting_id)

        if not meeting:
            return not_found_response("Meeting not found")

        updated_meeting = await self.crud.update(
            db=db,
            db_obj=meeting,
            obj_in=data,
        )

        return success_response(
            "Meeting updated successfully",
            data=updated_meeting,
        )

    
    async def delete_meeting(
        self,
        meeting_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        meeting = await self.crud.get(db=db, uuid=meeting_id)

        if not meeting:
            return not_found_response("Meeting not found")

        await self.crud.remove(db=db, db_obj=meeting)

        return success_response(
            "Meeting deleted successfully",
            data=None,
        )