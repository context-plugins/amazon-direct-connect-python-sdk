from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeVirtualGateways(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_VIRTUAL_GATEWAYS = "OvertureService.DescribeVirtualGateways"

    __str__ = str.__str__


XAmzTargetDescribeVirtualGatewaysOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeVirtualGateways | str, open_enum_validator(XAmzTargetDescribeVirtualGateways)
]
