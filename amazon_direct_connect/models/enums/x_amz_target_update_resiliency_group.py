from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateResiliencyGroup(str, Enum):
    OVERTURE_SERVICE_UPDATE_RESILIENCY_GROUP = "OvertureService.UpdateResiliencyGroup"

    __str__ = str.__str__


XAmzTargetUpdateResiliencyGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateResiliencyGroup | str, open_enum_validator(XAmzTargetUpdateResiliencyGroup)
]
