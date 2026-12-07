from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateVirtualInterface(str, Enum):
    OVERTURE_SERVICE_ASSOCIATE_VIRTUAL_INTERFACE = "OvertureService.AssociateVirtualInterface"

    __str__ = str.__str__


XAmzTargetAssociateVirtualInterfaceOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateVirtualInterface | str, open_enum_validator(XAmzTargetAssociateVirtualInterface)
]
