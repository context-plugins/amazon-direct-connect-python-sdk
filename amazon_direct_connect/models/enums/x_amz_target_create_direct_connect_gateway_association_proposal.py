from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDirectConnectGatewayAssociationProposal(str, Enum):
    OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL = "OvertureService.CreateDirectConnectGatewayAssociationProposal"

    __str__ = str.__str__


XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDirectConnectGatewayAssociationProposal | str,
    open_enum_validator(XAmzTargetCreateDirectConnectGatewayAssociationProposal),
]
