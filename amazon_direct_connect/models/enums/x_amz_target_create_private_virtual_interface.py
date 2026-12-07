from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePrivateVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CREATE_PRIVATE_VIRTUAL_INTERFACE = "OvertureService.CreatePrivateVirtualInterface"

    __str__ = str.__str__


XAmzTargetCreatePrivateVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePrivateVirtualInterface | str, open_enum_validator(XAmzTargetCreatePrivateVirtualInterface)
]
