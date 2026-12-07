from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateConnectionFromLag(str, Enum):
    OVERTURE_SERVICE_DISASSOCIATE_CONNECTION_FROM_LAG = "OvertureService.DisassociateConnectionFromLag"

    __str__ = str.__str__


XAmzTargetDisassociateConnectionFromLagOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateConnectionFromLag | str, open_enum_validator(XAmzTargetDisassociateConnectionFromLag)
]
