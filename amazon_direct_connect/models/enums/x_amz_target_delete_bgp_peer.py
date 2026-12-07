from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBgpPeer(str, Enum):
    OVERTURE_SERVICE_DELETE_BGP_PEER = "OvertureService.DeleteBGPPeer"

    __str__ = str.__str__


XAmzTargetDeleteBgpPeerOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBgpPeer | str, open_enum_validator(XAmzTargetDeleteBgpPeer)
]
