# Shipping Box Calculator

A small FastAPI service that estimates the number of shipping boxes needed for a
list of packages.

## Run

Use Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The service listens at `http://127.0.0.1:8000`. Interactive API documentation is
available at `/docs`.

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

An empty array returns `{"boxes_required": 0}`. Invalid fields (missing values,
non-positive or non-finite dimensions, negative or non-finite weight, or extra
fields) return FastAPI's standard `422` validation response. A package that
cannot fit in any catalogue box returns `422` with `detail.code` set to
`unpackable_package` and its package ID.

## Packing decisions and assumptions

- The box catalogue is defined in `app/packing.py` and uses the dimensions and
  weight capacities from the exercise.
- Packages may be rotated; dimensions are compared after trying all axis
  permutations.
- To keep the geometry check simple and unquestionably valid, packages share a
  box only when they can be laid side-by-side in one aligned row along one axis.
  Stacking or general 2D/3D placement is not attempted. The total row length,
  the two cross-section dimensions of every package, and the sum of package
  weights must all fit.
- The service uses first-fit decreasing by package volume, then weight. When a
  new box is needed, it selects the largest-volume catalogue box that can fit
  the package to avoid fragmenting packages across small boxes. This is a
  deterministic heuristic, not a guarantee of globally minimum box count.

## Test

```powershell
python -m pytest
```
