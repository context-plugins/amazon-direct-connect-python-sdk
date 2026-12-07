from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConfirmCustomerAgreement(str, Enum):
    OVERTURE_SERVICE_CONFIRM_CUSTOMER_AGREEMENT = "OvertureService.ConfirmCustomerAgreement"

    __str__ = str.__str__


XAmzTargetConfirmCustomerAgreementOrStr: TypeAlias = Annotated[
    XAmzTargetConfirmCustomerAgreement | str, open_enum_validator(XAmzTargetConfirmCustomerAgreement)
]
