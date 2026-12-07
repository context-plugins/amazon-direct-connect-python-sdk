from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmPrivateVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CONFIRM_PRIVATE_VIRTUAL_INTERFACE = "OvertureService.ConfirmPrivateVirtualInterface"

    __str__ = str.__str__


XAmzTargetConfirmPrivateVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmPrivateVirtualInterface | str, open_enum_validator(XAmzTargetConfirmPrivateVirtualInterface)
]
