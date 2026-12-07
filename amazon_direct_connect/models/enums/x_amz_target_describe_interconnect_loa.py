from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInterconnectLoa(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_INTERCONNECT_LOA = "OvertureService.DescribeInterconnectLoa"

    __str__ = str.__str__


XAmzTargetDescribeInterconnectLoaOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInterconnectLoa | str, open_enum_validator(XAmzTargetDescribeInterconnectLoa)
]
