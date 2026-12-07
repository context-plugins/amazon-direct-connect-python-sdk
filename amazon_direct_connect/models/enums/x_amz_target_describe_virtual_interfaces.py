from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeVirtualInterfaces(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_VIRTUAL_INTERFACES = "OvertureService.DescribeVirtualInterfaces"

    __str__ = str.__str__


XAmzTargetDescribeVirtualInterfacesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeVirtualInterfaces | str, open_enum_validator(XAmzTargetDescribeVirtualInterfaces)
]
