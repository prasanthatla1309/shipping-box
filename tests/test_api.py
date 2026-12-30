import asyncio

import httpx

from app.main import app


async def _post_packages(payload: list[dict[str, int | float]]) -> httpx.Response:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        return await client.post("/packages", json=payload)


def post_packages(payload: list[dict[str, int | float]]) -> httpx.Response:
    return asyncio.run(_post_packages(payload))


def test_post_packages_returns_box_count() -> None:
    response = post_packages(
        [
            {"id": 123, "width": 10, "height": 10, "length": 10, "weight": 5},
            {"id": 125, "width": 5, "height": 5, "length": 10, "weight": 10},
        ]
    )

    assert response.status_code == 200
    assert response.json() == {"boxes_required": 1}


def test_empty_input_returns_zero() -> None:
    response = post_packages([])

    assert response.status_code == 200
    assert response.json() == {"boxes_required": 0}


def test_zero_weight_is_valid() -> None:
    response = post_packages(
        [{"id": 1, "width": 1, "height": 1, "length": 1, "weight": 0}]
    )

    assert response.status_code == 200
    assert response.json() == {"boxes_required": 1}


def test_invalid_package_returns_validation_error() -> None:
    response = post_packages(
        [{"id": 1, "width": -1, "height": 2, "length": 3, "weight": 4}]
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", 0, "width"]


def test_missing_package_field_returns_validation_error() -> None:
    response = post_packages(
        [{"id": 1, "width": 1, "height": 2, "weight": 4}]
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", 0, "length"]


def test_unfit_package_returns_explicit_error() -> None:
    response = post_packages(
        [{"id": 9, "width": 401, "height": 10, "length": 10, "weight": 1}]
    )

    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "unpackable_package"
    assert response.json()["detail"]["package_id"] == 9
