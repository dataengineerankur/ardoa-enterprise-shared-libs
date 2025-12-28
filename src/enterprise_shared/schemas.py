from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field


class CustomerRowV1(BaseModel):
    schema_version: Literal[1] = 1
    id: int
    email: str
    country: str


class CustomerRowV2(BaseModel):
    schema_version: Literal[2] = 2
    id: int
    email: str
    country: str
    loyalty_tier: str = Field(description="New in v2")


class ContractError(ValueError):
    pass


