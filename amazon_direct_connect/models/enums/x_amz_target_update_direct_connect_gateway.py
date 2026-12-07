from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDirectConnectGateway(str, Enum):
    OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY = "OvertureService.UpdateDirectConnectGateway"

    __str__ = str.__str__


XAmzTargetUpdateDirectConnectGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDirectConnectGateway | str, open_enum_validator(XAmzTargetUpdateDirectConnectGateway)
]
