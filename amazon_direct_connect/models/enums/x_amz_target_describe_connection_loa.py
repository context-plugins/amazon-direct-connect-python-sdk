from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConnectionLoa(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_CONNECTION_LOA = "OvertureService.DescribeConnectionLoa"

    __str__ = str.__str__


XAmzTargetDescribeConnectionLoaOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConnectionLoa | str, open_enum_validator(XAmzTargetDescribeConnectionLoa)
]
