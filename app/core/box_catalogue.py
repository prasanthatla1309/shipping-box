from dataclasses import dataclass


@dataclass(frozen=True)
class BoxType:
    name: str
    width: float
    height: float
    length: float
    max_weight: float


BOX_CATALOGUE = (
    BoxType("A", 150, 150, 150, 1000),
    BoxType("B", 100, 200, 100, 1000),
    BoxType("C", 300, 400, 300, 3000),
)
