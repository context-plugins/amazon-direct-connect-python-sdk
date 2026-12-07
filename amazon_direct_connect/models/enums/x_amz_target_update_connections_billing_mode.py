from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateConnectionsBillingMode(str, Enum):
    OVERTURE_SERVICE_UPDATE_CONNECTIONS_BILLING_MODE = "OvertureService.UpdateConnectionsBillingMode"

    __str__ = str.__str__


XAmzTargetUpdateConnectionsBillingModeOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateConnectionsBillingMode | str, open_enum_validator(XAmzTargetUpdateConnectionsBillingMode)
]
