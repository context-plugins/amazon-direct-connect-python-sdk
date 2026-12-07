from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamilyRoute(str, Enum):
    """The address family of the route. The valid values are ipv4 and ipv6."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyRouteOrStr: TypeAlias = Annotated[AddressFamilyRoute | str, open_enum_validator(AddressFamilyRoute)]
