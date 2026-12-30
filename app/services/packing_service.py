from app.core.box_catalogue import BOX_CATALOGUE
from app.exceptions.handlers import UnpackablePackageError


def _fits_in_row(packages, box):
    return (
        sum(package.weight for package in packages) <= box.max_weight
        and sum(package.width for package in packages) <= box.width
        and max(package.height for package in packages) <= box.height
        and max(package.length for package in packages) <= box.length
    )


def _get_fitting_boxes(packages):
    return [
        box
        for box in BOX_CATALOGUE
        if _fits_in_row(packages, box)
    ]


def _smallest_box(boxes):
    return min(
        boxes,
        key=lambda box: box.width * box.height * box.length,
    )


def count_boxes(packages):
    if not packages:
        return 0

    boxes = []
    ordered_packages = sorted(
        packages,
        key=lambda package: package.width * package.height * package.length,
        reverse=True
    )

    for package in ordered_packages:
        for index, (_, contents) in enumerate(boxes):
            combined_packages = contents + [package]
            fitting_boxes = _get_fitting_boxes(combined_packages)
            if fitting_boxes:
                boxes[index] = (
                    _smallest_box(fitting_boxes),
                    combined_packages,
                )
                break
        else:
            fitting_boxes = _get_fitting_boxes([package])
            if not fitting_boxes:
                raise UnpackablePackageError(package.id)
            boxes.append((_smallest_box(fitting_boxes), [package]))

    return len(boxes)
