from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateConnection(str, Enum):
    OVERTURE_SERVICE_CREATE_CONNECTION = "OvertureService.CreateConnection"

    __str__ = str.__str__


XAmzTargetCreateConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateConnection | str, open_enum_validator(XAmzTargetCreateConnection)
]
