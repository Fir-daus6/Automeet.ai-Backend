from typing import Any, Optional, Dict
from fastapi import status, HTTPException
from fastapi.responses import JSONResponse


def success_response(
    message: str = "Success",
    data: Any = None,
    status_code: int = status.HTTP_200_OK,
    headers: Optional[Dict[str, str]] = None,
):
    payload = {
        "status": status_code,
        "detail": message,
    }

    if data is not None:
        payload["data"] = data

    if headers:
        return JSONResponse(content=payload, status_code=status_code, headers=headers)

    return payload


def created_response(
    message: str = "Created",
    data: Any = None,
):
    return success_response(
        message=message,
        data=data,
        status_code=status.HTTP_201_CREATED,
    )


def bad_request_response(message: str = "Bad request"):
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=message,
    )


def not_found_response(message: str = "Not found"):
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=message,
    )


def conflict_response(message: str = "Conflict"):
    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail=message,
    )


def unauthorized_response(message: str = "Unauthorized"):
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=message,
    )


def forbidden_response(message: str = "Forbidden"):
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=message,
    )