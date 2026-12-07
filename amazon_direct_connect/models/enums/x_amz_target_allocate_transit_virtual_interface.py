from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocateTransitVirtualInterface(str, Enum):
    OVERTURE_SERVICE_ALLOCATE_TRANSIT_VIRTUAL_INTERFACE = "OvertureService.AllocateTransitVirtualInterface"

    __str__ = str.__str__


XAmzTargetAllocateTransitVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetAllocateTransitVirtualInterface | str, open_enum_validator(XAmzTargetAllocateTransitVirtualInterface)
]
