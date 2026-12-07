from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDirectConnectGatewayAssociation(str, Enum):
    OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION = "OvertureService.UpdateDirectConnectGatewayAssociation"

    __str__ = str.__str__


XAmzTargetUpdateDirectConnectGatewayAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDirectConnectGatewayAssociation | str,
    open_enum_validator(XAmzTargetUpdateDirectConnectGatewayAssociation),
]
