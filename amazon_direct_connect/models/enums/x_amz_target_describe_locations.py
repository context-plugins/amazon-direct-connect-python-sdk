from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocations(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_LOCATIONS = "OvertureService.DescribeLocations"

    __str__ = str.__str__


XAmzTargetDescribeLocationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocations | str, open_enum_validator(XAmzTargetDescribeLocations)
]
