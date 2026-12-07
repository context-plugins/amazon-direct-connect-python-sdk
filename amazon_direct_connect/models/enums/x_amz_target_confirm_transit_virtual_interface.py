from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmTransitVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CONFIRM_TRANSIT_VIRTUAL_INTERFACE = "OvertureService.ConfirmTransitVirtualInterface"

    __str__ = str.__str__


XAmzTargetConfirmTransitVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmTransitVirtualInterface | str, open_enum_validator(XAmzTargetConfirmTransitVirtualInterface)
]
