from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVirtualInterface(str, Enum):
    OVERTURE_SERVICE_DELETE_VIRTUAL_INTERFACE = "OvertureService.DeleteVirtualInterface"

    __str__ = str.__str__


XAmzTargetDeleteVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVirtualInterface | str, open_enum_validator(XAmzTargetDeleteVirtualInterface)
]
