from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConnectionsOnInterconnect(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_CONNECTIONS_ON_INTERCONNECT = "OvertureService.DescribeConnectionsOnInterconnect"

    __str__ = str.__str__


XAmzTargetDescribeConnectionsOnInterconnectOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConnectionsOnInterconnect | str, open_enum_validator(XAmzTargetDescribeConnectionsOnInterconnect)
]
