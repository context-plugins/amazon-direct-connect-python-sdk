from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLag(str, Enum):
    OVERTURE_SERVICE_DELETE_LAG = "OvertureService.DeleteLag"

    __str__ = str.__str__


XAmzTargetDeleteLagOrStr: TypeAlias = Annotated[XAmzTargetDeleteLag | str, open_enum_validator(XAmzTargetDeleteLag)]
