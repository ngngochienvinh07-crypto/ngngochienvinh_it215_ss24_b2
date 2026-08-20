from pydantic import BaseModel


class OrderActionResponse(BaseModel):
    """Schema chuẩn cho các response trả về khi thao tác với đơn hàng"""
    status: str
    message: str


class RejectedResponse(BaseModel):
    """Schema chuẩn cho response khi bị Middleware chặn quyền (403)"""
    status: str
    reason: str
