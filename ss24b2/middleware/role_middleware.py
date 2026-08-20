from enum import Enum
from typing import Callable

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class Role(str, Enum):
    DISPATCHER = "DISPATCHER"
    DRIVER = "DRIVER"
    CUSTOMER_SUPPORT = "CUSTOMER_SUPPORT"


# Bảng phân quyền tập trung: (method, path) -> tập vai trò được phép
PERMISSION_MAP = {
    ("POST", "/api/v1/orders/assign"): {
        Role.DISPATCHER
    },
    ("PATCH", "/api/v1/orders/status"): {
        Role.DISPATCHER,
        Role.DRIVER
    },
    ("GET", "/api/v1/orders/track"): {
        Role.DISPATCHER,
        Role.DRIVER,
        Role.CUSTOMER_SUPPORT
    }
}


class RoleCheckMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable):

        method = request.method
        path = request.url.path

        allowed_roles = PERMISSION_MAP.get((method, path), set())
        if not allowed_roles:
            return await call_next(request)

        role = request.headers.get("X-Role-Identity")
        if role not in allowed_roles:
            return JSONResponse(
                content={
                    "status": "Rejected",
                    "reason": "Unauthorized action for this role"
                },
                status_code=status.HTTP_403_FORBIDDEN
            )

        return await call_next(request)
