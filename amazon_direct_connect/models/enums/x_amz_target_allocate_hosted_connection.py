from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocateHostedConnection(str, Enum):
    OVERTURE_SERVICE_ALLOCATE_HOSTED_CONNECTION = "OvertureService.AllocateHostedConnection"

    __str__ = str.__str__


XAmzTargetAllocateHostedConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetAllocateHostedConnection | str, open_enum_validator(XAmzTargetAllocateHostedConnection)
]
