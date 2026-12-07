from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLags(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_LAGS = "OvertureService.DescribeLags"

    __str__ = str.__str__


XAmzTargetDescribeLagsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLags | str, open_enum_validator(XAmzTargetDescribeLags)
]
