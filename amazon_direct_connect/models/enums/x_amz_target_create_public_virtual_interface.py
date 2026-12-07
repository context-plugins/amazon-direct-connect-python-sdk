from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePublicVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CREATE_PUBLIC_VIRTUAL_INTERFACE = "OvertureService.CreatePublicVirtualInterface"

    __str__ = str.__str__


XAmzTargetCreatePublicVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePublicVirtualInterface | str, open_enum_validator(XAmzTargetCreatePublicVirtualInterface)
]
