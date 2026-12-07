from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateMacSecKey(str, Enum):
    OVERTURE_SERVICE_ASSOCIATE_MAC_SEC_KEY = "OvertureService.AssociateMacSecKey"

    __str__ = str.__str__


XAmzTargetAssociateMacSecKeyOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateMacSecKey | str, open_enum_validator(XAmzTargetAssociateMacSecKey)
]
