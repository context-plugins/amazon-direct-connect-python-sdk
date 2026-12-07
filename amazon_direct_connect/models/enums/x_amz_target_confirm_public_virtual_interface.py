from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmPublicVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CONFIRM_PUBLIC_VIRTUAL_INTERFACE = "OvertureService.ConfirmPublicVirtualInterface"

    __str__ = str.__str__


XAmzTargetConfirmPublicVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmPublicVirtualInterface | str, open_enum_validator(XAmzTargetConfirmPublicVirtualInterface)
]
