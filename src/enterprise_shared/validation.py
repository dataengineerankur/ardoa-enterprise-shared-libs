from __future__ import annotations

from typing import Any, Dict, List

from enterprise_shared.schemas import ContractError, CustomerRowV1, CustomerRowV2


def validate_customer_rows(*, rows: List[Dict[str, Any]]) -> None:
    """
    Contract validator used at boundaries.
    Realistic behavior:
    - Accept v1 or v2 rows.
    - Enforce schema_version consistency inside a batch.
    """
    if not rows:
        raise ContractError("Data contract failure: no rows")
    ver = rows[0].get("schema_version", 1)
    for r in rows:
        if r.get("schema_version", ver) != ver:
            raise ContractError("Data contract failure: mixed schema versions in one batch")
    if ver == 1:
        for r in rows:
            CustomerRowV1(**r)
    elif ver == 2:
        for r in rows:
            CustomerRowV2(**r)
    else:
        raise ContractError(f"Data contract failure: unsupported schema_version={ver}")


