from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartBgpFailoverTest(str, Enum):
    OVERTURE_SERVICE_START_BGP_FAILOVER_TEST = "OvertureService.StartBgpFailoverTest"

    __str__ = str.__str__


XAmzTargetStartBgpFailoverTestOrStr: TypeAlias = Annotated[
    XAmzTargetStartBgpFailoverTest | str, open_enum_validator(XAmzTargetStartBgpFailoverTest)
]
