from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLag(str, Enum):
    OVERTURE_SERVICE_CREATE_LAG = "OvertureService.CreateLag"

    __str__ = str.__str__


XAmzTargetCreateLagOrStr: TypeAlias = Annotated[XAmzTargetCreateLag | str, open_enum_validator(XAmzTargetCreateLag)]
