from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDirectConnectGateway(str, Enum):
    OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY = "OvertureService.DeleteDirectConnectGateway"

    __str__ = str.__str__


XAmzTargetDeleteDirectConnectGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDirectConnectGateway | str, open_enum_validator(XAmzTargetDeleteDirectConnectGateway)
]
