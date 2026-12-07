from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateVirtualInterfaceAttributes(str, Enum):
    OVERTURE_SERVICE_UPDATE_VIRTUAL_INTERFACE_ATTRIBUTES = "OvertureService.UpdateVirtualInterfaceAttributes"

    __str__ = str.__str__


XAmzTargetUpdateVirtualInterfaceAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateVirtualInterfaceAttributes | str, open_enum_validator(XAmzTargetUpdateVirtualInterfaceAttributes)
]
