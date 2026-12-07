from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocatePrivateVirtualInterface(str, Enum):
    OVERTURE_SERVICE_ALLOCATE_PRIVATE_VIRTUAL_INTERFACE = "OvertureService.AllocatePrivateVirtualInterface"

    __str__ = str.__str__


XAmzTargetAllocatePrivateVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetAllocatePrivateVirtualInterface | str, open_enum_validator(XAmzTargetAllocatePrivateVirtualInterface)
]
