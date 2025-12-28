from __future__ import annotations

import pytest

from enterprise_shared.schemas import ContractError
from enterprise_shared.validation import validate_customer_rows


def test_validate_customer_rows_v1_ok() -> None:
    validate_customer_rows(rows=[{"schema_version": 1, "id": 1, "email": "a@example.com", "country": "US"}])


def test_validate_customer_rows_v2_ok() -> None:
    validate_customer_rows(
        rows=[{"schema_version": 2, "id": 1, "email": "a@example.com", "country": "US", "loyalty_tier": "gold"}]
    )


def test_validate_customer_rows_mixed_versions_fails() -> None:
    with pytest.raises(ContractError):
        validate_customer_rows(
            rows=[
                {"schema_version": 1, "id": 1, "email": "a@example.com", "country": "US"},
                {"schema_version": 2, "id": 2, "email": "b@example.com", "country": "US", "loyalty_tier": "gold"},
            ]
        )


