from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInterconnect(str, Enum):
    OVERTURE_SERVICE_CREATE_INTERCONNECT = "OvertureService.CreateInterconnect"

    __str__ = str.__str__


XAmzTargetCreateInterconnectOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInterconnect | str, open_enum_validator(XAmzTargetCreateInterconnect)
]
