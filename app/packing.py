from dataclasses import dataclass
from itertools import permutations

from app.models import Package


@dataclass(frozen=True)
class BoxType:
    name: str
    width: float
    height: float
    length: float
    max_weight: float

    @property
    def dimensions(self) -> tuple[float, float, float]:
        return (self.width, self.height, self.length)


BOX_CATALOGUE = (
    BoxType("A", 150, 150, 150, 1000),
    BoxType("B", 100, 200, 100, 1000),
    BoxType("C", 300, 400, 300, 3000),
)


class UnpackablePackageError(ValueError):
    def __init__(self, package_id: int) -> None:
        self.package_id = package_id
        super().__init__(f"Package {package_id} does not fit in any available box.")


@dataclass
class _PackedBox:
    box_type: BoxType
    packages: list[Package]


def _smallest_axis_length(package: Package, box: BoxType, axis: int) -> float | None:
    for dimensions in sorted(permutations(package.dimensions), key=lambda dims: dims[axis]):
        if all(
            dimensions[cross_axis] <= box.dimensions[cross_axis]
            for cross_axis in range(3)
            if cross_axis != axis
        ):
            return dimensions[axis]
    return None


def _fits_in_one_row(packages: list[Package], box: BoxType) -> bool:
    if sum(package.weight for package in packages) > box.max_weight:
        return False

    for axis, capacity in enumerate(box.dimensions):
        used_length = 0.0
        for package in packages:
            axis_length = _smallest_axis_length(package, box, axis)
            if axis_length is None:
                break
            used_length += axis_length
        else:
            if used_length <= capacity:
                return True

    return False


def _box_types_that_fit(package: Package) -> list[BoxType]:
    return [
        box
        for box in BOX_CATALOGUE
        if package.weight <= box.max_weight
        and _fits_in_one_row([package], box)
    ]


def count_boxes(packages: list[Package]) -> int:
    """Pack packages with first-fit decreasing, using aligned single-row layouts."""
    if not packages:
        return 0

    fitting_types: dict[int, list[BoxType]] = {}
    for package in packages:
        fitting_types[id(package)] = _box_types_that_fit(package)
        if not fitting_types[id(package)]:
            raise UnpackablePackageError(package.id)

    ordered_packages = sorted(
        packages,
        key=lambda package: (
            -package.width * package.height * package.length,
            -package.weight,
            package.id,
        ),
    )
    packed_boxes: list[_PackedBox] = []

    for package in ordered_packages:
        for packed_box in packed_boxes:
            if _fits_in_one_row(packed_box.packages + [package], packed_box.box_type):
                packed_box.packages.append(package)
                break
        else:
            largest_box = max(
                fitting_types[id(package)],
                key=lambda box: box.width * box.height * box.length,
            )
            packed_boxes.append(_PackedBox(largest_box, [package]))

    return len(packed_boxes)
