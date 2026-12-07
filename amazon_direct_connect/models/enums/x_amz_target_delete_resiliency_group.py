from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResiliencyGroup(str, Enum):
    OVERTURE_SERVICE_DELETE_RESILIENCY_GROUP = "OvertureService.DeleteResiliencyGroup"

    __str__ = str.__str__


XAmzTargetDeleteResiliencyGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResiliencyGroup | str, open_enum_validator(XAmzTargetDeleteResiliencyGroup)
]
