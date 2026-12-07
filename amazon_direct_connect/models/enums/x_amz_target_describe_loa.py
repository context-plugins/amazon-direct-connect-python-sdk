from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLoa(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_LOA = "OvertureService.DescribeLoa"

    __str__ = str.__str__


XAmzTargetDescribeLoaOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLoa | str, open_enum_validator(XAmzTargetDescribeLoa)
]
