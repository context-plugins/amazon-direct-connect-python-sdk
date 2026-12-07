from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVirtualInterfaceTestHistory(str, Enum):
    OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_TEST_HISTORY = "OvertureService.ListVirtualInterfaceTestHistory"

    __str__ = str.__str__


XAmzTargetListVirtualInterfaceTestHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListVirtualInterfaceTestHistory | str, open_enum_validator(XAmzTargetListVirtualInterfaceTestHistory)
]
