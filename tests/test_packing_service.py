import pytest

from app.exceptions.handlers import UnpackablePackageError
from app.models.schemas import Package
from app.services.packing_service import count_boxes


def package(
    package_id: int,
    width: float = 10,
    height: float = 10,
    length: float = 10,
    weight: float = 5,
) -> Package:
    return Package(
        id=package_id,
        width=width,
        height=height,
        length=length,
        weight=weight,
    )


def test_empty_list_needs_no_boxes() -> None:
    assert count_boxes([]) == 0


def test_small_packages_share_box() -> None:
    assert count_boxes([package(1), package(2)]) == 1


def test_packages_share_box_in_same_row() -> None:
    packages = [
        package(1, width=100, height=10, length=10),
        package(2, width=100, height=10, length=10),
    ]

    assert count_boxes(packages) == 1


def test_box_can_grow_to_fit_another_package_in_the_same_row() -> None:
    packages = [
        package(1, width=90, height=50, length=50),
        package(2, width=90, height=50, length=50),
    ]

    assert count_boxes(packages) == 1


def test_weight_capacity_requires_separate_boxes() -> None:
    packages = [package(1, weight=2000), package(2, weight=1500)]

    assert count_boxes(packages) == 2


def test_dimension_limit_requires_separate_boxes() -> None:
    packages = [
        package(1, width=290, height=290, length=290),
        package(2, width=290, height=290, length=290),
    ]

    # Each fits in a C box, but both do not fit together along any box axis.
    assert count_boxes(packages) == 2


def test_package_that_exceeds_catalogue_is_reported() -> None:
    with pytest.raises(UnpackablePackageError, match="Package 7"):
        count_boxes([package(7, width=301, height=10, length=10)])


def test_package_that_only_fits_after_rotation_is_rejected() -> None:
    with pytest.raises(UnpackablePackageError, match="Package 8"):
        count_boxes([package(8, width=400, height=200, length=100)])
