from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDirectConnectGateways(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAYS = "OvertureService.DescribeDirectConnectGateways"

    __str__ = str.__str__


XAmzTargetDescribeDirectConnectGatewaysOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDirectConnectGateways | str, open_enum_validator(XAmzTargetDescribeDirectConnectGateways)
]
