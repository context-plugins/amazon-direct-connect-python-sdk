from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRouterConfiguration(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_ROUTER_CONFIGURATION = "OvertureService.DescribeRouterConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeRouterConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRouterConfiguration | str, open_enum_validator(XAmzTargetDescribeRouterConfiguration)
]
