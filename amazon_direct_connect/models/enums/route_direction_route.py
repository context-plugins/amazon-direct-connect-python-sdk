from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RouteDirectionRoute(str, Enum):
    """The direction of the route. The valid values are accepted (received from the customer network) and advertised
    (advertised to the customer network)."""

    ACCEPTED = "accepted"
    ADVERTISED = "advertised"

    __str__ = str.__str__


RouteDirectionRouteOrStr: TypeAlias = Annotated[RouteDirectionRoute | str, open_enum_validator(RouteDirectionRoute)]
