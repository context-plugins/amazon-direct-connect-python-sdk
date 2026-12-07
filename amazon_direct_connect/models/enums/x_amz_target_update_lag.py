from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLag(str, Enum):
    OVERTURE_SERVICE_UPDATE_LAG = "OvertureService.UpdateLag"

    __str__ = str.__str__


XAmzTargetUpdateLagOrStr: TypeAlias = Annotated[XAmzTargetUpdateLag | str, open_enum_validator(XAmzTargetUpdateLag)]
