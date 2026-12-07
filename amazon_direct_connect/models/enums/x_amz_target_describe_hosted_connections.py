from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeHostedConnections(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_HOSTED_CONNECTIONS = "OvertureService.DescribeHostedConnections"

    __str__ = str.__str__


XAmzTargetDescribeHostedConnectionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeHostedConnections | str, open_enum_validator(XAmzTargetDescribeHostedConnections)
]
