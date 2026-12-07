from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDirectConnectGatewayAssociation(str, Enum):
    OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION = "OvertureService.CreateDirectConnectGatewayAssociation"

    __str__ = str.__str__


XAmzTargetCreateDirectConnectGatewayAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDirectConnectGatewayAssociation | str,
    open_enum_validator(XAmzTargetCreateDirectConnectGatewayAssociation),
]
