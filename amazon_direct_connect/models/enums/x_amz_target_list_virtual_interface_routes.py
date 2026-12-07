from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVirtualInterfaceRoutes(str, Enum):
    OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_ROUTES = "OvertureService.ListVirtualInterfaceRoutes"

    __str__ = str.__str__


XAmzTargetListVirtualInterfaceRoutesOrStr: TypeAlias = Annotated[
    XAmzTargetListVirtualInterfaceRoutes | str, open_enum_validator(XAmzTargetListVirtualInterfaceRoutes)
]
