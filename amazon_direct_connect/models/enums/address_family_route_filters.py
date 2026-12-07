from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamilyRouteFilters(str, Enum):
    """The address family of the routes to return. The valid values are ipv4 and ipv6."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyRouteFiltersOrStr: TypeAlias = Annotated[
    AddressFamilyRouteFilters | str, open_enum_validator(AddressFamilyRouteFilters)
]
