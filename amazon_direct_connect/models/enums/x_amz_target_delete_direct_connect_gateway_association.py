from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDirectConnectGatewayAssociation(str, Enum):
    OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION = "OvertureService.DeleteDirectConnectGatewayAssociation"

    __str__ = str.__str__


XAmzTargetDeleteDirectConnectGatewayAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDirectConnectGatewayAssociation | str,
    open_enum_validator(XAmzTargetDeleteDirectConnectGatewayAssociation),
]
