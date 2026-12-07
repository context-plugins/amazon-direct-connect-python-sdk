from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateConnectionsToResiliencyGroup(str, Enum):
    OVERTURE_SERVICE_ASSOCIATE_CONNECTIONS_TO_RESILIENCY_GROUP = "OvertureService.AssociateConnectionsToResiliencyGroup"

    __str__ = str.__str__


XAmzTargetAssociateConnectionsToResiliencyGroupOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateConnectionsToResiliencyGroup | str,
    open_enum_validator(XAmzTargetAssociateConnectionsToResiliencyGroup),
]
