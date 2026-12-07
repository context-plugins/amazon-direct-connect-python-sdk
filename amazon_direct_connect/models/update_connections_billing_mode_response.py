from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection import Connection, ConnectionDict
from .enums.billing_mode_update_connections_billing_mode_response import (
    BillingModeUpdateConnectionsBillingModeResponseOrStr,
)


class UpdateConnectionsBillingModeResponse(SdkBaseModel):
    billing_mode: Optional[BillingModeUpdateConnectionsBillingModeResponseOrStr] = Field(
        default=UNSET, alias="billingMode"
    )
    """The billing mode applied to the connections."""

    connections: Optional[list[Connection]] = UNSET
    """The connections with the updated billing mode."""


class UpdateConnectionsBillingModeResponseDict(TypedDict):
    billing_mode: NotRequired[BillingModeUpdateConnectionsBillingModeResponseOrStr]
    connections: NotRequired[list[ConnectionDict]]
