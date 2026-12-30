# Shipping Box Calculator

A small FastAPI service that estimates how many boxes are needed for a list of
packages using the fixed box catalogue in `app/core/box_catalogue.py`.

## Build and run locally

From the project root, use Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The service listens at `http://127.0.0.1:8000`; interactive API documentation
is at `http://127.0.0.1:8000/docs`. To run the `app.main` entry point directly
while debugging, use `python -m app.main` from the project root.

There is no separate compile step. To build and run the Docker image instead:

```powershell
docker build -t shipping-box-service .
docker run --rm -p 8000:8000 shipping-box-service
```

## API

`POST /packages` accepts a JSON array:

```json
[
  { "id": 123, "width": 10, "height": 10, "length": 10, "weight": 5 },
  { "id": 125, "width": 5, "height": 5, "length": 10, "weight": 10 }
]
```

Successful response (`200`):

```json
{ "boxes_required": 1 }
```

An empty array returns `{"boxes_required": 0}`. Each package needs an integer
`id`, positive finite dimensions, and a non-negative finite weight. Extra or
missing fields and invalid values return FastAPI's `422` validation response.
A package that cannot fit any catalogue box returns `422` with
`detail.code: "unpackable_package"` and the package ID.

## Packing approach and assumptions

- Packages are sorted from largest volume to smallest, then placed into the
  first existing box group that can hold them.
- Packages keep their given orientation. A group is packed in one row along
  the box width: widths add together, while the maximum package height and
  length must fit. Packages are not rotated or stacked.
- The sum of package weights must not exceed the box's weight limit.
- When a package joins a group, that group can use a larger catalogue box if
  needed. The service selects the smallest-volume box type that fits the
  group's packages. A new group starts with the smallest type that fits its
  package.
- The catalogue is fixed in `app/core/box_catalogue.py`.

This is a simple, deterministic heuristic, not a guarantee of the globally
fewest boxes or the least unused box volume. Sorting by volume and trying
existing groups first helps find sharing opportunities, but an earlier
placement can affect what fits later. The row-only rule is conservative and
doesn't model general 2D or 3D packing.

## Tests

Install the requirements as described above, then run:

```powershell
python -m pytest
```

## With more time

I would improve the packing logic by exploring more package rotations and different 3D arrangements to use the available box space more efficiently. I would also improve the placement logic to handle complex package combinations, reduce unused space, and avoid unnecessary boxes. Finally, I would add more test cases to identify cases where the current heuristic could produce a better packing result.
