from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocateConnectionOnInterconnect(str, Enum):
    OVERTURE_SERVICE_ALLOCATE_CONNECTION_ON_INTERCONNECT = "OvertureService.AllocateConnectionOnInterconnect"

    __str__ = str.__str__


XAmzTargetAllocateConnectionOnInterconnectOrStr: TypeAlias = Annotated[
    XAmzTargetAllocateConnectionOnInterconnect | str, open_enum_validator(XAmzTargetAllocateConnectionOnInterconnect)
]
