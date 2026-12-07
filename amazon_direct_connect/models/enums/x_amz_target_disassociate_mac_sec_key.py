from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateMacSecKey(str, Enum):
    OVERTURE_SERVICE_DISASSOCIATE_MAC_SEC_KEY = "OvertureService.DisassociateMacSecKey"

    __str__ = str.__str__


XAmzTargetDisassociateMacSecKeyOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateMacSecKey | str, open_enum_validator(XAmzTargetDisassociateMacSecKey)
]
