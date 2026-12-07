from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAllocatePublicVirtualInterface(str, Enum):
    OVERTURE_SERVICE_ALLOCATE_PUBLIC_VIRTUAL_INTERFACE = "OvertureService.AllocatePublicVirtualInterface"

    __str__ = str.__str__


XAmzTargetAllocatePublicVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetAllocatePublicVirtualInterface | str, open_enum_validator(XAmzTargetAllocatePublicVirtualInterface)
]
