from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDirectConnectGatewayAssociations(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATIONS = "OvertureService.DescribeDirectConnectGatewayAssociations"

    __str__ = str.__str__


XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDirectConnectGatewayAssociations | str,
    open_enum_validator(XAmzTargetDescribeDirectConnectGatewayAssociations),
]
