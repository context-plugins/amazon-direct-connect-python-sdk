from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateConnectionsFromResiliencyGroup(str, Enum):
    OVERTURE_SERVICE_DISASSOCIATE_CONNECTIONS_FROM_RESILIENCY_GROUP = "OvertureService.DisassociateConnectionsFromResiliencyGroup"

    __str__ = str.__str__


XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateConnectionsFromResiliencyGroup | str,
    open_enum_validator(XAmzTargetDisassociateConnectionsFromResiliencyGroup),
]
