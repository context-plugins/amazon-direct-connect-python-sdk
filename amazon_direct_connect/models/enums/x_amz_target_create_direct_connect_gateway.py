from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDirectConnectGateway(str, Enum):
    OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY = "OvertureService.CreateDirectConnectGateway"

    __str__ = str.__str__


XAmzTargetCreateDirectConnectGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDirectConnectGateway | str, open_enum_validator(XAmzTargetCreateDirectConnectGateway)
]
