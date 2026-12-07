from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmConnection(str, Enum):
    OVERTURE_SERVICE_CONFIRM_CONNECTION = "OvertureService.ConfirmConnection"

    __str__ = str.__str__


XAmzTargetConfirmConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmConnection | str, open_enum_validator(XAmzTargetConfirmConnection)
]
