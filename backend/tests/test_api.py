import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_calculate_success():
    response = client.post("/calculate", json={"expression": "2 + 3 * 4"})
    assert response.status_code == 200
    assert response.json() == {"result": 14.0}


@pytest.mark.parametrize(
    ("expression", "message"),
    [
        ("10 / 0", "Division by zero"),
        ("5 // 0", "Division by zero"),
        ("2 +", "Syntax error"),
        ("__import__('os')", "Unsupported syntax"),
        ("9 ** 9 ** 9", "Exponent too large"),
    ],
)
def test_calculation_errors_return_400(expression, message):
    response = client.post("/calculate", json={"expression": expression})
    assert response.status_code == 400
    assert message in response.json()["detail"]


@pytest.mark.parametrize("payload", [{}, {"expression": ""}, {"expression": 5}])
def test_invalid_payload_returns_422(payload):
    assert client.post("/calculate", json=payload).status_code == 422


def test_overlong_expression_returns_422():
    response = client.post("/calculate", json={"expression": "1" * 201})
    assert response.status_code == 422
