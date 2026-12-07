from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResiliencyGroup(str, Enum):
    OVERTURE_SERVICE_GET_RESILIENCY_GROUP = "OvertureService.GetResiliencyGroup"

    __str__ = str.__str__


XAmzTargetGetResiliencyGroupOrStr: TypeAlias = Annotated[
    XAmzTargetGetResiliencyGroup | str, open_enum_validator(XAmzTargetGetResiliencyGroup)
]
