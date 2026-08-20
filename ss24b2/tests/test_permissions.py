"""
File kiểm thử cho 3 kịch bản trong đề bài (Phần 4 - Tài liệu bàn giao).
Chạy: python -m pytest tests/test_permissions.py -v
"""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_kich_ban_1_chan_quyen():
    # DRIVER gọi API chỉ dành cho DISPATCHER => phải bị chặn 403
    response = client.post(
        "/api/v1/orders/assign",
        headers={"X-Role-Identity": "DRIVER", "Origin": "https://driver.flashmove.io"},
    )
    assert response.status_code == 403
    assert response.json() == {
        "status": "Rejected",
        "reason": "Unauthorized action for this role",
    }


def test_kich_ban_2_duyet_quyen():
    # DISPATCHER gọi đúng API của mình => phải trả về 200
    response = client.post(
        "/api/v1/orders/assign",
        headers={"X-Role-Identity": "DISPATCHER", "Origin": "https://hub.flashmove.io"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_kich_ban_3_cors_domain_la():
    # Origin lạ, không nằm trong whitelist => KHÔNG có header Access-Control-Allow-Origin
    response = client.get(
        "/api/v1/orders/track",
        headers={"X-Role-Identity": "DISPATCHER", "Origin": "https://evil-competitor.com"},
    )
    assert response.headers.get("access-control-allow-origin") is None


def test_kich_ban_3_doi_chung_cors_domain_hop_le():
    # Origin hợp lệ => PHẢI có header Access-Control-Allow-Origin
    response = client.get(
        "/api/v1/orders/track",
        headers={"X-Role-Identity": "DISPATCHER", "Origin": "https://hub.flashmove.io"},
    )
    assert response.headers.get("access-control-allow-origin") == "https://hub.flashmove.io"
