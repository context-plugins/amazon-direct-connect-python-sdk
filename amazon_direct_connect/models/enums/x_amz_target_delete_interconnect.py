from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInterconnect(str, Enum):
    OVERTURE_SERVICE_DELETE_INTERCONNECT = "OvertureService.DeleteInterconnect"

    __str__ = str.__str__


XAmzTargetDeleteInterconnectOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInterconnect | str, open_enum_validator(XAmzTargetDeleteInterconnect)
]
