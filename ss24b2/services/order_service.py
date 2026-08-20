from schemas.order_schema import OrderActionResponse


class OrderService:
    """
    Lớp xử lý nghiệp vụ liên quan đến đơn hàng.
    Router sẽ gọi xuống Service, Service không quan tâm request/response HTTP,
    chỉ tập trung vào logic nghiệp vụ thuần túy.
    """

    @staticmethod
    def assign_order() -> OrderActionResponse:
        # Nghiệp vụ: DISPATCHER gán đơn hàng cho tài xế
        return OrderActionResponse(
            status="success",
            message="Đơn hàng đã được gán cho tài xế",
        )

    @staticmethod
    def update_order_status() -> OrderActionResponse:
        # Nghiệp vụ: DISPATCHER hoặc DRIVER cập nhật trạng thái đơn hàng
        return OrderActionResponse(
            status="success",
            message="Trạng thái đơn hàng đã được cập nhật",
        )

    @staticmethod
    def track_order() -> OrderActionResponse:
        # Nghiệp vụ: xem tiến trình đơn hàng (mọi vai trò đều được xem)
        return OrderActionResponse(
            status="success",
            message="Đơn hàng đang được giao, tài xế đang lấy hàng",
        )
