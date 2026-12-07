from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConnections(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_CONNECTIONS = "OvertureService.DescribeConnections"

    __str__ = str.__str__


XAmzTargetDescribeConnectionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConnections | str, open_enum_validator(XAmzTargetDescribeConnections)
]
