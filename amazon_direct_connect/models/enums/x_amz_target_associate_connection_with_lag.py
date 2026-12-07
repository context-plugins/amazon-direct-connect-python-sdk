from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateConnectionWithLag(str, Enum):
    OVERTURE_SERVICE_ASSOCIATE_CONNECTION_WITH_LAG = "OvertureService.AssociateConnectionWithLag"

    __str__ = str.__str__


XAmzTargetAssociateConnectionWithLagOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateConnectionWithLag | str, open_enum_validator(XAmzTargetAssociateConnectionWithLag)
]
