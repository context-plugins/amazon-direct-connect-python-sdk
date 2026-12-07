from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDirectConnectGatewayAssociationProposals(str, Enum):
    OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSALS = "OvertureService.DescribeDirectConnectGatewayAssociationProposals"

    __str__ = str.__str__


XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDirectConnectGatewayAssociationProposals | str,
    open_enum_validator(XAmzTargetDescribeDirectConnectGatewayAssociationProposals),
]
