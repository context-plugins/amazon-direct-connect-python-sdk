from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateHostedConnection(str, Enum):
    OVERTURE_SERVICE_ASSOCIATE_HOSTED_CONNECTION = "OvertureService.AssociateHostedConnection"

    __str__ = str.__str__


XAmzTargetAssociateHostedConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateHostedConnection | str, open_enum_validator(XAmzTargetAssociateHostedConnection)
]
