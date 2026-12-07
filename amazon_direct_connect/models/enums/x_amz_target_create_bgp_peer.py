from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateBgpPeer(str, Enum):
    OVERTURE_SERVICE_CREATE_BGP_PEER = "OvertureService.CreateBGPPeer"

    __str__ = str.__str__


XAmzTargetCreateBgpPeerOrStr: TypeAlias = Annotated[
    XAmzTargetCreateBgpPeer | str, open_enum_validator(XAmzTargetCreateBgpPeer)
]
