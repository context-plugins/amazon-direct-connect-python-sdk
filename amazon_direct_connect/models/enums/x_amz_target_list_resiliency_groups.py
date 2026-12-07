from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResiliencyGroups(str, Enum):
    OVERTURE_SERVICE_LIST_RESILIENCY_GROUPS = "OvertureService.ListResiliencyGroups"

    __str__ = str.__str__


XAmzTargetListResiliencyGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListResiliencyGroups | str, open_enum_validator(XAmzTargetListResiliencyGroups)
]
