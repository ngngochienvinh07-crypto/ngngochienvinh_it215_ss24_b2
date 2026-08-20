from fastapi import APIRouter

from schemas.order_schema import OrderActionResponse
from services.order_service import OrderService

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])


@router.post("/assign", response_model=OrderActionResponse)
def assign_order():
    # Quyền hạn: chỉ DISPATCHER (được kiểm tra bởi RoleCheckMiddleware)
    return OrderService.assign_order()


@router.patch("/status", response_model=OrderActionResponse)
def update_order_status():
    # Quyền hạn: DISPATCHER và DRIVER (được kiểm tra bởi RoleCheckMiddleware)
    return OrderService.update_order_status()


@router.get("/track", response_model=OrderActionResponse)
def track_order():
    # Quyền hạn: cả 3 vai trò (được kiểm tra bởi RoleCheckMiddleware)
    return OrderService.track_order()
