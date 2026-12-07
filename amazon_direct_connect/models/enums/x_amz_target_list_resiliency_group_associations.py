from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResiliencyGroupAssociations(str, Enum):
    OVERTURE_SERVICE_LIST_RESILIENCY_GROUP_ASSOCIATIONS = "OvertureService.ListResiliencyGroupAssociations"

    __str__ = str.__str__


XAmzTargetListResiliencyGroupAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetListResiliencyGroupAssociations | str, open_enum_validator(XAmzTargetListResiliencyGroupAssociations)
]
