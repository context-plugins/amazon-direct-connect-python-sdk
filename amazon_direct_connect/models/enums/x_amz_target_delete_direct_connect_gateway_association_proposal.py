from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDirectConnectGatewayAssociationProposal(str, Enum):
    OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL = "OvertureService.DeleteDirectConnectGatewayAssociationProposal"

    __str__ = str.__str__


XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDirectConnectGatewayAssociationProposal | str,
    open_enum_validator(XAmzTargetDeleteDirectConnectGatewayAssociationProposal),
]
