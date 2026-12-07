from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConnection(str, Enum):
    OVERTURE_SERVICE_DELETE_CONNECTION = "OvertureService.DeleteConnection"

    __str__ = str.__str__


XAmzTargetDeleteConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConnection | str, open_enum_validator(XAmzTargetDeleteConnection)
]
