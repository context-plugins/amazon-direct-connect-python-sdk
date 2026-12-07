from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInterconnects(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_INTERCONNECTS = "OvertureService.DescribeInterconnects"

    __str__ = str.__str__


XAmzTargetDescribeInterconnectsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInterconnects | str, open_enum_validator(XAmzTargetDescribeInterconnects)
]
