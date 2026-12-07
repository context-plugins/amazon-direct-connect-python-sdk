from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTransitVirtualInterface(str, Enum):
    OVERTURE_SERVICE_CREATE_TRANSIT_VIRTUAL_INTERFACE = "OvertureService.CreateTransitVirtualInterface"

    __str__ = str.__str__


XAmzTargetCreateTransitVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreateTransitVirtualInterface | str, open_enum_validator(XAmzTargetCreateTransitVirtualInterface)
]
