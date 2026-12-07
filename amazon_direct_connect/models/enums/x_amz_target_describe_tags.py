from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTags(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_TAGS = "OvertureService.DescribeTags"

    __str__ = str.__str__


XAmzTargetDescribeTagsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTags | str, open_enum_validator(XAmzTargetDescribeTags)
]
