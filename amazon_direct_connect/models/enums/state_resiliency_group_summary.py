from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateResiliencyGroupSummary(str, Enum):
    """The state of the resiliency group."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateResiliencyGroupSummaryOrStr: TypeAlias = Annotated[
    StateResiliencyGroupSummary | str, open_enum_validator(StateResiliencyGroupSummary)
]
