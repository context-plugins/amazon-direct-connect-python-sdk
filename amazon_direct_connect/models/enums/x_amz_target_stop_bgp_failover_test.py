from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopBgpFailoverTest(str, Enum):
    OVERTURE_SERVICE_STOP_BGP_FAILOVER_TEST = "OvertureService.StopBgpFailoverTest"

    __str__ = str.__str__


XAmzTargetStopBgpFailoverTestOrStr: TypeAlias = Annotated[
    XAmzTargetStopBgpFailoverTest | str, open_enum_validator(XAmzTargetStopBgpFailoverTest)
]
