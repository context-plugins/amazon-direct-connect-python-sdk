from .address_family import AddressFamily, AddressFamilyOrStr
from .address_family_route import AddressFamilyRoute, AddressFamilyRouteOrStr
from .address_family_route_filters import AddressFamilyRouteFilters, AddressFamilyRouteFiltersOrStr
from .association_state import AssociationState, AssociationStateOrStr
from .attachment_state import AttachmentState, AttachmentStateOrStr
from .attachment_type import AttachmentType, AttachmentTypeOrStr
from .bgp_peer_state import BgpPeerState, BgpPeerStateOrStr
from .bgp_status import BgpStatus, BgpStatusOrStr
from .billing_mode import BillingMode, BillingModeOrStr
from .billing_mode_connection import BillingModeConnection, BillingModeConnectionOrStr
from .billing_mode_create_connection_request import (
    BillingModeCreateConnectionRequest,
    BillingModeCreateConnectionRequestOrStr,
)
from .billing_mode_create_lag_request import BillingModeCreateLagRequest, BillingModeCreateLagRequestOrStr
from .billing_mode_lag import BillingModeLag, BillingModeLagOrStr
from .billing_mode_update_connections_billing_mode_request import (
    BillingModeUpdateConnectionsBillingModeRequest,
    BillingModeUpdateConnectionsBillingModeRequestOrStr,
)
from .billing_mode_update_connections_billing_mode_response import (
    BillingModeUpdateConnectionsBillingModeResponse,
    BillingModeUpdateConnectionsBillingModeResponseOrStr,
)
from .connection_state import ConnectionState, ConnectionStateOrStr
from .direct_connect_gateway_state import DirectConnectGatewayState, DirectConnectGatewayStateOrStr
from .has_logical_redundancy import HasLogicalRedundancy, HasLogicalRedundancyOrStr
from .has_logical_redundancy_interconnect import HasLogicalRedundancyInterconnect, HasLogicalRedundancyInterconnectOrStr
from .has_logical_redundancy_lag import HasLogicalRedundancyLag, HasLogicalRedundancyLagOrStr
from .intended_resiliency_model import IntendedResiliencyModel, IntendedResiliencyModelOrStr
from .interconnect_state import InterconnectState, InterconnectStateOrStr
from .lag_state import LagState, LagStateOrStr
from .loa_content_type import LoaContentType, LoaContentTypeOrStr
from .nni_partner_type import NniPartnerType, NniPartnerTypeOrStr
from .path_type import PathType, PathTypeOrStr
from .proposal_state import ProposalState, ProposalStateOrStr
from .resiliency_group_type import ResiliencyGroupType, ResiliencyGroupTypeOrStr
from .route_direction import RouteDirection, RouteDirectionOrStr
from .route_direction_route import RouteDirectionRoute, RouteDirectionRouteOrStr
from .state import State, StateOrStr
from .state_aws_direct_connect_resiliency_group_api import (
    StateAwsDirectConnectResiliencyGroupApi,
    StateAwsDirectConnectResiliencyGroupApiOrStr,
)
from .state_resiliency_group_summary import StateResiliencyGroupSummary, StateResiliencyGroupSummaryOrStr
from .type import Type, TypeOrStr
from .virtual_interface_state import VirtualInterfaceState, VirtualInterfaceStateOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_allocate_connection_on_interconnect import (
    XAmzTargetAllocateConnectionOnInterconnect,
    XAmzTargetAllocateConnectionOnInterconnectOrStr,
)
from .x_amz_target_allocate_hosted_connection import (
    XAmzTargetAllocateHostedConnection,
    XAmzTargetAllocateHostedConnectionOrStr,
)
from .x_amz_target_allocate_private_virtual_interface import (
    XAmzTargetAllocatePrivateVirtualInterface,
    XAmzTargetAllocatePrivateVirtualInterfaceOrStr,
)
from .x_amz_target_allocate_public_virtual_interface import (
    XAmzTargetAllocatePublicVirtualInterface,
    XAmzTargetAllocatePublicVirtualInterfaceOrStr,
)
from .x_amz_target_allocate_transit_virtual_interface import (
    XAmzTargetAllocateTransitVirtualInterface,
    XAmzTargetAllocateTransitVirtualInterfaceOrStr,
)
from .x_amz_target_associate_connection_with_lag import (
    XAmzTargetAssociateConnectionWithLag,
    XAmzTargetAssociateConnectionWithLagOrStr,
)
from .x_amz_target_associate_connections_to_resiliency_group import (
    XAmzTargetAssociateConnectionsToResiliencyGroup,
    XAmzTargetAssociateConnectionsToResiliencyGroupOrStr,
)
from .x_amz_target_associate_hosted_connection import (
    XAmzTargetAssociateHostedConnection,
    XAmzTargetAssociateHostedConnectionOrStr,
)
from .x_amz_target_associate_mac_sec_key import XAmzTargetAssociateMacSecKey, XAmzTargetAssociateMacSecKeyOrStr
from .x_amz_target_associate_virtual_interface import (
    XAmzTargetAssociateVirtualInterface,
    XAmzTargetAssociateVirtualInterfaceOrStr,
)
from .x_amz_target_aws_direct_connect_resiliency_group_api import (
    XAmzTargetAwsDirectConnectResiliencyGroupApi,
    XAmzTargetAwsDirectConnectResiliencyGroupApiOrStr,
)
from .x_amz_target_confirm_connection import XAmzTargetConfirmConnection, XAmzTargetConfirmConnectionOrStr
from .x_amz_target_confirm_customer_agreement import (
    XAmzTargetConfirmCustomerAgreement,
    XAmzTargetConfirmCustomerAgreementOrStr,
)
from .x_amz_target_confirm_private_virtual_interface import (
    XAmzTargetConfirmPrivateVirtualInterface,
    XAmzTargetConfirmPrivateVirtualInterfaceOrStr,
)
from .x_amz_target_confirm_public_virtual_interface import (
    XAmzTargetConfirmPublicVirtualInterface,
    XAmzTargetConfirmPublicVirtualInterfaceOrStr,
)
from .x_amz_target_confirm_transit_virtual_interface import (
    XAmzTargetConfirmTransitVirtualInterface,
    XAmzTargetConfirmTransitVirtualInterfaceOrStr,
)
from .x_amz_target_create_bgp_peer import XAmzTargetCreateBgpPeer, XAmzTargetCreateBgpPeerOrStr
from .x_amz_target_create_connection import XAmzTargetCreateConnection, XAmzTargetCreateConnectionOrStr
from .x_amz_target_create_direct_connect_gateway import (
    XAmzTargetCreateDirectConnectGateway,
    XAmzTargetCreateDirectConnectGatewayOrStr,
)
from .x_amz_target_create_direct_connect_gateway_association import (
    XAmzTargetCreateDirectConnectGatewayAssociation,
    XAmzTargetCreateDirectConnectGatewayAssociationOrStr,
)
from .x_amz_target_create_direct_connect_gateway_association_proposal import (
    XAmzTargetCreateDirectConnectGatewayAssociationProposal,
    XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr,
)
from .x_amz_target_create_interconnect import XAmzTargetCreateInterconnect, XAmzTargetCreateInterconnectOrStr
from .x_amz_target_create_lag import XAmzTargetCreateLag, XAmzTargetCreateLagOrStr
from .x_amz_target_create_private_virtual_interface import (
    XAmzTargetCreatePrivateVirtualInterface,
    XAmzTargetCreatePrivateVirtualInterfaceOrStr,
)
from .x_amz_target_create_public_virtual_interface import (
    XAmzTargetCreatePublicVirtualInterface,
    XAmzTargetCreatePublicVirtualInterfaceOrStr,
)
from .x_amz_target_create_transit_virtual_interface import (
    XAmzTargetCreateTransitVirtualInterface,
    XAmzTargetCreateTransitVirtualInterfaceOrStr,
)
from .x_amz_target_delete_bgp_peer import XAmzTargetDeleteBgpPeer, XAmzTargetDeleteBgpPeerOrStr
from .x_amz_target_delete_connection import XAmzTargetDeleteConnection, XAmzTargetDeleteConnectionOrStr
from .x_amz_target_delete_direct_connect_gateway import (
    XAmzTargetDeleteDirectConnectGateway,
    XAmzTargetDeleteDirectConnectGatewayOrStr,
)
from .x_amz_target_delete_direct_connect_gateway_association import (
    XAmzTargetDeleteDirectConnectGatewayAssociation,
    XAmzTargetDeleteDirectConnectGatewayAssociationOrStr,
)
from .x_amz_target_delete_direct_connect_gateway_association_proposal import (
    XAmzTargetDeleteDirectConnectGatewayAssociationProposal,
    XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr,
)
from .x_amz_target_delete_interconnect import XAmzTargetDeleteInterconnect, XAmzTargetDeleteInterconnectOrStr
from .x_amz_target_delete_lag import XAmzTargetDeleteLag, XAmzTargetDeleteLagOrStr
from .x_amz_target_delete_resiliency_group import XAmzTargetDeleteResiliencyGroup, XAmzTargetDeleteResiliencyGroupOrStr
from .x_amz_target_delete_virtual_interface import (
    XAmzTargetDeleteVirtualInterface,
    XAmzTargetDeleteVirtualInterfaceOrStr,
)
from .x_amz_target_describe_connection_loa import XAmzTargetDescribeConnectionLoa, XAmzTargetDescribeConnectionLoaOrStr
from .x_amz_target_describe_connections import XAmzTargetDescribeConnections, XAmzTargetDescribeConnectionsOrStr
from .x_amz_target_describe_connections_on_interconnect import (
    XAmzTargetDescribeConnectionsOnInterconnect,
    XAmzTargetDescribeConnectionsOnInterconnectOrStr,
)
from .x_amz_target_describe_customer_metadata import (
    XAmzTargetDescribeCustomerMetadata,
    XAmzTargetDescribeCustomerMetadataOrStr,
)
from .x_amz_target_describe_direct_connect_gateway_association_proposals import (
    XAmzTargetDescribeDirectConnectGatewayAssociationProposals,
    XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr,
)
from .x_amz_target_describe_direct_connect_gateway_associations import (
    XAmzTargetDescribeDirectConnectGatewayAssociations,
    XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr,
)
from .x_amz_target_describe_direct_connect_gateway_attachments import (
    XAmzTargetDescribeDirectConnectGatewayAttachments,
    XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr,
)
from .x_amz_target_describe_direct_connect_gateways import (
    XAmzTargetDescribeDirectConnectGateways,
    XAmzTargetDescribeDirectConnectGatewaysOrStr,
)
from .x_amz_target_describe_hosted_connections import (
    XAmzTargetDescribeHostedConnections,
    XAmzTargetDescribeHostedConnectionsOrStr,
)
from .x_amz_target_describe_interconnect_loa import (
    XAmzTargetDescribeInterconnectLoa,
    XAmzTargetDescribeInterconnectLoaOrStr,
)
from .x_amz_target_describe_interconnects import XAmzTargetDescribeInterconnects, XAmzTargetDescribeInterconnectsOrStr
from .x_amz_target_describe_lags import XAmzTargetDescribeLags, XAmzTargetDescribeLagsOrStr
from .x_amz_target_describe_loa import XAmzTargetDescribeLoa, XAmzTargetDescribeLoaOrStr
from .x_amz_target_describe_locations import XAmzTargetDescribeLocations, XAmzTargetDescribeLocationsOrStr
from .x_amz_target_describe_router_configuration import (
    XAmzTargetDescribeRouterConfiguration,
    XAmzTargetDescribeRouterConfigurationOrStr,
)
from .x_amz_target_describe_tags import XAmzTargetDescribeTags, XAmzTargetDescribeTagsOrStr
from .x_amz_target_describe_virtual_gateways import (
    XAmzTargetDescribeVirtualGateways,
    XAmzTargetDescribeVirtualGatewaysOrStr,
)
from .x_amz_target_describe_virtual_interfaces import (
    XAmzTargetDescribeVirtualInterfaces,
    XAmzTargetDescribeVirtualInterfacesOrStr,
)
from .x_amz_target_disassociate_connection_from_lag import (
    XAmzTargetDisassociateConnectionFromLag,
    XAmzTargetDisassociateConnectionFromLagOrStr,
)
from .x_amz_target_disassociate_connections_from_resiliency_group import (
    XAmzTargetDisassociateConnectionsFromResiliencyGroup,
    XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr,
)
from .x_amz_target_disassociate_mac_sec_key import XAmzTargetDisassociateMacSecKey, XAmzTargetDisassociateMacSecKeyOrStr
from .x_amz_target_get_resiliency_group import XAmzTargetGetResiliencyGroup, XAmzTargetGetResiliencyGroupOrStr
from .x_amz_target_list_resiliency_group_associations import (
    XAmzTargetListResiliencyGroupAssociations,
    XAmzTargetListResiliencyGroupAssociationsOrStr,
)
from .x_amz_target_list_resiliency_groups import XAmzTargetListResiliencyGroups, XAmzTargetListResiliencyGroupsOrStr
from .x_amz_target_list_virtual_interface_routes import (
    XAmzTargetListVirtualInterfaceRoutes,
    XAmzTargetListVirtualInterfaceRoutesOrStr,
)
from .x_amz_target_list_virtual_interface_test_history import (
    XAmzTargetListVirtualInterfaceTestHistory,
    XAmzTargetListVirtualInterfaceTestHistoryOrStr,
)
from .x_amz_target_start_bgp_failover_test import XAmzTargetStartBgpFailoverTest, XAmzTargetStartBgpFailoverTestOrStr
from .x_amz_target_stop_bgp_failover_test import XAmzTargetStopBgpFailoverTest, XAmzTargetStopBgpFailoverTestOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_connection import XAmzTargetUpdateConnection, XAmzTargetUpdateConnectionOrStr
from .x_amz_target_update_connections_billing_mode import (
    XAmzTargetUpdateConnectionsBillingMode,
    XAmzTargetUpdateConnectionsBillingModeOrStr,
)
from .x_amz_target_update_direct_connect_gateway import (
    XAmzTargetUpdateDirectConnectGateway,
    XAmzTargetUpdateDirectConnectGatewayOrStr,
)
from .x_amz_target_update_direct_connect_gateway_association import (
    XAmzTargetUpdateDirectConnectGatewayAssociation,
    XAmzTargetUpdateDirectConnectGatewayAssociationOrStr,
)
from .x_amz_target_update_lag import XAmzTargetUpdateLag, XAmzTargetUpdateLagOrStr
from .x_amz_target_update_resiliency_group import XAmzTargetUpdateResiliencyGroup, XAmzTargetUpdateResiliencyGroupOrStr
from .x_amz_target_update_virtual_interface_attributes import (
    XAmzTargetUpdateVirtualInterfaceAttributes,
    XAmzTargetUpdateVirtualInterfaceAttributesOrStr,
)

__all__ = [
    "AddressFamily",
    "AddressFamilyOrStr",
    "AddressFamilyRoute",
    "AddressFamilyRouteFilters",
    "AddressFamilyRouteFiltersOrStr",
    "AddressFamilyRouteOrStr",
    "AssociationState",
    "AssociationStateOrStr",
    "AttachmentState",
    "AttachmentStateOrStr",
    "AttachmentType",
    "AttachmentTypeOrStr",
    "BgpPeerState",
    "BgpPeerStateOrStr",
    "BgpStatus",
    "BgpStatusOrStr",
    "BillingMode",
    "BillingModeConnection",
    "BillingModeConnectionOrStr",
    "BillingModeCreateConnectionRequest",
    "BillingModeCreateConnectionRequestOrStr",
    "BillingModeCreateLagRequest",
    "BillingModeCreateLagRequestOrStr",
    "BillingModeLag",
    "BillingModeLagOrStr",
    "BillingModeOrStr",
    "BillingModeUpdateConnectionsBillingModeRequest",
    "BillingModeUpdateConnectionsBillingModeRequestOrStr",
    "BillingModeUpdateConnectionsBillingModeResponse",
    "BillingModeUpdateConnectionsBillingModeResponseOrStr",
    "ConnectionState",
    "ConnectionStateOrStr",
    "DirectConnectGatewayState",
    "DirectConnectGatewayStateOrStr",
    "HasLogicalRedundancy",
    "HasLogicalRedundancyInterconnect",
    "HasLogicalRedundancyInterconnectOrStr",
    "HasLogicalRedundancyLag",
    "HasLogicalRedundancyLagOrStr",
    "HasLogicalRedundancyOrStr",
    "IntendedResiliencyModel",
    "IntendedResiliencyModelOrStr",
    "InterconnectState",
    "InterconnectStateOrStr",
    "LagState",
    "LagStateOrStr",
    "LoaContentType",
    "LoaContentTypeOrStr",
    "NniPartnerType",
    "NniPartnerTypeOrStr",
    "PathType",
    "PathTypeOrStr",
    "ProposalState",
    "ProposalStateOrStr",
    "ResiliencyGroupType",
    "ResiliencyGroupTypeOrStr",
    "RouteDirection",
    "RouteDirectionOrStr",
    "RouteDirectionRoute",
    "RouteDirectionRouteOrStr",
    "State",
    "StateAwsDirectConnectResiliencyGroupApi",
    "StateAwsDirectConnectResiliencyGroupApiOrStr",
    "StateOrStr",
    "StateResiliencyGroupSummary",
    "StateResiliencyGroupSummaryOrStr",
    "Type",
    "TypeOrStr",
    "VirtualInterfaceState",
    "VirtualInterfaceStateOrStr",
    "XAmzTarget",
    "XAmzTargetAllocateConnectionOnInterconnect",
    "XAmzTargetAllocateConnectionOnInterconnectOrStr",
    "XAmzTargetAllocateHostedConnection",
    "XAmzTargetAllocateHostedConnectionOrStr",
    "XAmzTargetAllocatePrivateVirtualInterface",
    "XAmzTargetAllocatePrivateVirtualInterfaceOrStr",
    "XAmzTargetAllocatePublicVirtualInterface",
    "XAmzTargetAllocatePublicVirtualInterfaceOrStr",
    "XAmzTargetAllocateTransitVirtualInterface",
    "XAmzTargetAllocateTransitVirtualInterfaceOrStr",
    "XAmzTargetAssociateConnectionWithLag",
    "XAmzTargetAssociateConnectionWithLagOrStr",
    "XAmzTargetAssociateConnectionsToResiliencyGroup",
    "XAmzTargetAssociateConnectionsToResiliencyGroupOrStr",
    "XAmzTargetAssociateHostedConnection",
    "XAmzTargetAssociateHostedConnectionOrStr",
    "XAmzTargetAssociateMacSecKey",
    "XAmzTargetAssociateMacSecKeyOrStr",
    "XAmzTargetAssociateVirtualInterface",
    "XAmzTargetAssociateVirtualInterfaceOrStr",
    "XAmzTargetAwsDirectConnectResiliencyGroupApi",
    "XAmzTargetAwsDirectConnectResiliencyGroupApiOrStr",
    "XAmzTargetConfirmConnection",
    "XAmzTargetConfirmConnectionOrStr",
    "XAmzTargetConfirmCustomerAgreement",
    "XAmzTargetConfirmCustomerAgreementOrStr",
    "XAmzTargetConfirmPrivateVirtualInterface",
    "XAmzTargetConfirmPrivateVirtualInterfaceOrStr",
    "XAmzTargetConfirmPublicVirtualInterface",
    "XAmzTargetConfirmPublicVirtualInterfaceOrStr",
    "XAmzTargetConfirmTransitVirtualInterface",
    "XAmzTargetConfirmTransitVirtualInterfaceOrStr",
    "XAmzTargetCreateBgpPeer",
    "XAmzTargetCreateBgpPeerOrStr",
    "XAmzTargetCreateConnection",
    "XAmzTargetCreateConnectionOrStr",
    "XAmzTargetCreateDirectConnectGateway",
    "XAmzTargetCreateDirectConnectGatewayAssociation",
    "XAmzTargetCreateDirectConnectGatewayAssociationOrStr",
    "XAmzTargetCreateDirectConnectGatewayAssociationProposal",
    "XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr",
    "XAmzTargetCreateDirectConnectGatewayOrStr",
    "XAmzTargetCreateInterconnect",
    "XAmzTargetCreateInterconnectOrStr",
    "XAmzTargetCreateLag",
    "XAmzTargetCreateLagOrStr",
    "XAmzTargetCreatePrivateVirtualInterface",
    "XAmzTargetCreatePrivateVirtualInterfaceOrStr",
    "XAmzTargetCreatePublicVirtualInterface",
    "XAmzTargetCreatePublicVirtualInterfaceOrStr",
    "XAmzTargetCreateTransitVirtualInterface",
    "XAmzTargetCreateTransitVirtualInterfaceOrStr",
    "XAmzTargetDeleteBgpPeer",
    "XAmzTargetDeleteBgpPeerOrStr",
    "XAmzTargetDeleteConnection",
    "XAmzTargetDeleteConnectionOrStr",
    "XAmzTargetDeleteDirectConnectGateway",
    "XAmzTargetDeleteDirectConnectGatewayAssociation",
    "XAmzTargetDeleteDirectConnectGatewayAssociationOrStr",
    "XAmzTargetDeleteDirectConnectGatewayAssociationProposal",
    "XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr",
    "XAmzTargetDeleteDirectConnectGatewayOrStr",
    "XAmzTargetDeleteInterconnect",
    "XAmzTargetDeleteInterconnectOrStr",
    "XAmzTargetDeleteLag",
    "XAmzTargetDeleteLagOrStr",
    "XAmzTargetDeleteResiliencyGroup",
    "XAmzTargetDeleteResiliencyGroupOrStr",
    "XAmzTargetDeleteVirtualInterface",
    "XAmzTargetDeleteVirtualInterfaceOrStr",
    "XAmzTargetDescribeConnectionLoa",
    "XAmzTargetDescribeConnectionLoaOrStr",
    "XAmzTargetDescribeConnections",
    "XAmzTargetDescribeConnectionsOnInterconnect",
    "XAmzTargetDescribeConnectionsOnInterconnectOrStr",
    "XAmzTargetDescribeConnectionsOrStr",
    "XAmzTargetDescribeCustomerMetadata",
    "XAmzTargetDescribeCustomerMetadataOrStr",
    "XAmzTargetDescribeDirectConnectGatewayAssociationProposals",
    "XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr",
    "XAmzTargetDescribeDirectConnectGatewayAssociations",
    "XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr",
    "XAmzTargetDescribeDirectConnectGatewayAttachments",
    "XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr",
    "XAmzTargetDescribeDirectConnectGateways",
    "XAmzTargetDescribeDirectConnectGatewaysOrStr",
    "XAmzTargetDescribeHostedConnections",
    "XAmzTargetDescribeHostedConnectionsOrStr",
    "XAmzTargetDescribeInterconnectLoa",
    "XAmzTargetDescribeInterconnectLoaOrStr",
    "XAmzTargetDescribeInterconnects",
    "XAmzTargetDescribeInterconnectsOrStr",
    "XAmzTargetDescribeLags",
    "XAmzTargetDescribeLagsOrStr",
    "XAmzTargetDescribeLoa",
    "XAmzTargetDescribeLoaOrStr",
    "XAmzTargetDescribeLocations",
    "XAmzTargetDescribeLocationsOrStr",
    "XAmzTargetDescribeRouterConfiguration",
    "XAmzTargetDescribeRouterConfigurationOrStr",
    "XAmzTargetDescribeTags",
    "XAmzTargetDescribeTagsOrStr",
    "XAmzTargetDescribeVirtualGateways",
    "XAmzTargetDescribeVirtualGatewaysOrStr",
    "XAmzTargetDescribeVirtualInterfaces",
    "XAmzTargetDescribeVirtualInterfacesOrStr",
    "XAmzTargetDisassociateConnectionFromLag",
    "XAmzTargetDisassociateConnectionFromLagOrStr",
    "XAmzTargetDisassociateConnectionsFromResiliencyGroup",
    "XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr",
    "XAmzTargetDisassociateMacSecKey",
    "XAmzTargetDisassociateMacSecKeyOrStr",
    "XAmzTargetGetResiliencyGroup",
    "XAmzTargetGetResiliencyGroupOrStr",
    "XAmzTargetListResiliencyGroupAssociations",
    "XAmzTargetListResiliencyGroupAssociationsOrStr",
    "XAmzTargetListResiliencyGroups",
    "XAmzTargetListResiliencyGroupsOrStr",
    "XAmzTargetListVirtualInterfaceRoutes",
    "XAmzTargetListVirtualInterfaceRoutesOrStr",
    "XAmzTargetListVirtualInterfaceTestHistory",
    "XAmzTargetListVirtualInterfaceTestHistoryOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetStartBgpFailoverTest",
    "XAmzTargetStartBgpFailoverTestOrStr",
    "XAmzTargetStopBgpFailoverTest",
    "XAmzTargetStopBgpFailoverTestOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateConnection",
    "XAmzTargetUpdateConnectionOrStr",
    "XAmzTargetUpdateConnectionsBillingMode",
    "XAmzTargetUpdateConnectionsBillingModeOrStr",
    "XAmzTargetUpdateDirectConnectGateway",
    "XAmzTargetUpdateDirectConnectGatewayAssociation",
    "XAmzTargetUpdateDirectConnectGatewayAssociationOrStr",
    "XAmzTargetUpdateDirectConnectGatewayOrStr",
    "XAmzTargetUpdateLag",
    "XAmzTargetUpdateLagOrStr",
    "XAmzTargetUpdateResiliencyGroup",
    "XAmzTargetUpdateResiliencyGroupOrStr",
    "XAmzTargetUpdateVirtualInterfaceAttributes",
    "XAmzTargetUpdateVirtualInterfaceAttributesOrStr",
]
