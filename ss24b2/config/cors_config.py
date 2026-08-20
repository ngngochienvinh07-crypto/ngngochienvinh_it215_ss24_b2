# Cấu hình CORS whitelist đa domain (Phần 4 của đề bài).
# Tách riêng thành 1 dict để main.py chỉ cần "spread" (**CORS_SETTINGS)
# vào add_middleware, dễ chỉnh sửa domain sau này mà không đụng vào main.py.

CORS_SETTINGS = {
    "allow_origins": [
        "https://driver.flashmove.io",   # Driver App
        "https://hub.flashmove.io",      # Coordinator Dashboard
    ],
    "allow_credentials": True,
    "allow_methods": ["GET", "POST", "PATCH"],
    "allow_headers": ["Content-Type", "X-Role-Identity"],
}
