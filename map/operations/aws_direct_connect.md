<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsDirectConnect — operations

Accessor: `client.aws_direct_connect` · Source: `amazon_direct_connect/apis/aws_direct_connect.py` · 63 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_direct_connect.accept_direct_connect_gateway_association_proposal

- **Route**: `POST /#AcceptDirectConnectGatewayAssociationProposal`
- **Auth**: `sigv4`
- **Signature**: `def accept_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptDirectConnectGatewayAssociationProposalErrorBody]`
- **Error**: `AcceptDirectConnectGatewayAssociationProposalErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_direct_connect/models/enums/x_amz_target.py` |
| `AcceptDirectConnectGatewayAssociationProposalErrorBody` | `amazon_direct_connect/errors/accept_direct_connect_gateway_association_proposal_error.py` |

### client.aws_direct_connect.allocate_connection_on_interconnect

- **Route**: `POST /#AllocateConnectionOnInterconnect`
- **Auth**: `sigv4`
- **Signature**: `def allocate_connection_on_interconnect(x_amz_target: XAmzTargetAllocateConnectionOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateConnectionOnInterconnectErrorBody]`
- **Error**: `AllocateConnectionOnInterconnectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateConnectionOnInterconnectOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_connection_on_interconnect.py` |
| `AllocateConnectionOnInterconnectErrorBody` | `amazon_direct_connect/errors/allocate_connection_on_interconnect_error.py` |

### client.aws_direct_connect.allocate_hosted_connection

- **Route**: `POST /#AllocateHostedConnection`
- **Auth**: `sigv4`
- **Signature**: `def allocate_hosted_connection(x_amz_target: XAmzTargetAllocateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateHostedConnectionErrorBody]`
- **Error**: `AllocateHostedConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateHostedConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_hosted_connection.py` |
| `AllocateHostedConnectionErrorBody` | `amazon_direct_connect/errors/allocate_hosted_connection_error.py` |

### client.aws_direct_connect.allocate_private_virtual_interface

- **Route**: `POST /#AllocatePrivateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_private_virtual_interface(x_amz_target: XAmzTargetAllocatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocatePrivateVirtualInterfaceErrorBody]`
- **Error**: `AllocatePrivateVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocatePrivateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_private_virtual_interface.py` |
| `AllocatePrivateVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/allocate_private_virtual_interface_error.py` |

### client.aws_direct_connect.allocate_public_virtual_interface

- **Route**: `POST /#AllocatePublicVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_public_virtual_interface(x_amz_target: XAmzTargetAllocatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocatePublicVirtualInterfaceErrorBody]`
- **Error**: `AllocatePublicVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocatePublicVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_public_virtual_interface.py` |
| `AllocatePublicVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/allocate_public_virtual_interface_error.py` |

### client.aws_direct_connect.allocate_transit_virtual_interface

- **Route**: `POST /#AllocateTransitVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_transit_virtual_interface(x_amz_target: XAmzTargetAllocateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateTransitVirtualInterfaceErrorBody]`
- **Error**: `AllocateTransitVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateTransitVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_transit_virtual_interface.py` |
| `AllocateTransitVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/allocate_transit_virtual_interface_error.py` |

### client.aws_direct_connect.associate_connection_with_lag

- **Route**: `POST /#AssociateConnectionWithLag`
- **Auth**: `sigv4`
- **Signature**: `def associate_connection_with_lag(x_amz_target: XAmzTargetAssociateConnectionWithLagOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateConnectionWithLagErrorBody]`
- **Error**: `AssociateConnectionWithLagErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateConnectionWithLagOrStr` | `amazon_direct_connect/models/enums/x_amz_target_associate_connection_with_lag.py` |
| `AssociateConnectionWithLagErrorBody` | `amazon_direct_connect/errors/associate_connection_with_lag_error.py` |

### client.aws_direct_connect.associate_hosted_connection

- **Route**: `POST /#AssociateHostedConnection`
- **Auth**: `sigv4`
- **Signature**: `def associate_hosted_connection(x_amz_target: XAmzTargetAssociateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateHostedConnectionErrorBody]`
- **Error**: `AssociateHostedConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateHostedConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_associate_hosted_connection.py` |
| `AssociateHostedConnectionErrorBody` | `amazon_direct_connect/errors/associate_hosted_connection_error.py` |

### client.aws_direct_connect.associate_mac_sec_key

- **Route**: `POST /#AssociateMacSecKey`
- **Auth**: `sigv4`
- **Signature**: `def associate_mac_sec_key(x_amz_target: XAmzTargetAssociateMacSecKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateMacSecKeyErrorBody]`
- **Error**: `AssociateMacSecKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateMacSecKeyOrStr` | `amazon_direct_connect/models/enums/x_amz_target_associate_mac_sec_key.py` |
| `AssociateMacSecKeyErrorBody` | `amazon_direct_connect/errors/associate_mac_sec_key_error.py` |

### client.aws_direct_connect.associate_virtual_interface

- **Route**: `POST /#AssociateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def associate_virtual_interface(x_amz_target: XAmzTargetAssociateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateVirtualInterfaceErrorBody]`
- **Error**: `AssociateVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_associate_virtual_interface.py` |
| `AssociateVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/associate_virtual_interface_error.py` |

### client.aws_direct_connect.confirm_connection

- **Route**: `POST /#ConfirmConnection`
- **Auth**: `sigv4`
- **Signature**: `def confirm_connection(x_amz_target: XAmzTargetConfirmConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmConnectionErrorBody]`
- **Error**: `ConfirmConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_connection.py` |
| `ConfirmConnectionErrorBody` | `amazon_direct_connect/errors/confirm_connection_error.py` |

### client.aws_direct_connect.confirm_customer_agreement

- **Route**: `POST /#ConfirmCustomerAgreement`
- **Auth**: `sigv4`
- **Signature**: `def confirm_customer_agreement(x_amz_target: XAmzTargetConfirmCustomerAgreementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmCustomerAgreementErrorBody]`
- **Error**: `ConfirmCustomerAgreementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmCustomerAgreementOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_customer_agreement.py` |
| `ConfirmCustomerAgreementErrorBody` | `amazon_direct_connect/errors/confirm_customer_agreement_error.py` |

### client.aws_direct_connect.confirm_private_virtual_interface

- **Route**: `POST /#ConfirmPrivateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_private_virtual_interface(x_amz_target: XAmzTargetConfirmPrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmPrivateVirtualInterfaceErrorBody]`
- **Error**: `ConfirmPrivateVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmPrivateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_private_virtual_interface.py` |
| `ConfirmPrivateVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/confirm_private_virtual_interface_error.py` |

### client.aws_direct_connect.confirm_public_virtual_interface

- **Route**: `POST /#ConfirmPublicVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_public_virtual_interface(x_amz_target: XAmzTargetConfirmPublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmPublicVirtualInterfaceErrorBody]`
- **Error**: `ConfirmPublicVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmPublicVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_public_virtual_interface.py` |
| `ConfirmPublicVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/confirm_public_virtual_interface_error.py` |

### client.aws_direct_connect.confirm_transit_virtual_interface

- **Route**: `POST /#ConfirmTransitVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_transit_virtual_interface(x_amz_target: XAmzTargetConfirmTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmTransitVirtualInterfaceErrorBody]`
- **Error**: `ConfirmTransitVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmTransitVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_transit_virtual_interface.py` |
| `ConfirmTransitVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/confirm_transit_virtual_interface_error.py` |

### client.aws_direct_connect.create_bgp_peer

- **Route**: `POST /#CreateBGPPeer`
- **Auth**: `sigv4`
- **Signature**: `def create_bgp_peer(x_amz_target: XAmzTargetCreateBgpPeerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBgpPeerErrorBody]`
- **Error**: `CreateBgpPeerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateBgpPeerOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_bgp_peer.py` |
| `CreateBgpPeerErrorBody` | `amazon_direct_connect/errors/create_bgp_peer_error.py` |

### client.aws_direct_connect.create_connection

- **Route**: `POST /#CreateConnection`
- **Auth**: `sigv4`
- **Signature**: `def create_connection(x_amz_target: XAmzTargetCreateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateConnectionErrorBody]`
- **Error**: `CreateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_connection.py` |
| `CreateConnectionErrorBody` | `amazon_direct_connect/errors/create_connection_error.py` |

### client.aws_direct_connect.create_direct_connect_gateway

- **Route**: `POST /#CreateDirectConnectGateway`
- **Auth**: `sigv4`
- **Signature**: `def create_direct_connect_gateway(x_amz_target: XAmzTargetCreateDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDirectConnectGatewayErrorBody]`
- **Error**: `CreateDirectConnectGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDirectConnectGatewayOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway.py` |
| `CreateDirectConnectGatewayErrorBody` | `amazon_direct_connect/errors/create_direct_connect_gateway_error.py` |

### client.aws_direct_connect.create_direct_connect_gateway_association

- **Route**: `POST /#CreateDirectConnectGatewayAssociation`
- **Auth**: `sigv4`
- **Signature**: `def create_direct_connect_gateway_association(x_amz_target: XAmzTargetCreateDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDirectConnectGatewayAssociationErrorBody]`
- **Error**: `CreateDirectConnectGatewayAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDirectConnectGatewayAssociationOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway_association.py` |
| `CreateDirectConnectGatewayAssociationErrorBody` | `amazon_direct_connect/errors/create_direct_connect_gateway_association_error.py` |

### client.aws_direct_connect.create_direct_connect_gateway_association_proposal

- **Route**: `POST /#CreateDirectConnectGatewayAssociationProposal`
- **Auth**: `sigv4`
- **Signature**: `def create_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDirectConnectGatewayAssociationProposalErrorBody]`
- **Error**: `CreateDirectConnectGatewayAssociationProposalErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway_association_proposal.py` |
| `CreateDirectConnectGatewayAssociationProposalErrorBody` | `amazon_direct_connect/errors/create_direct_connect_gateway_association_proposal_error.py` |

### client.aws_direct_connect.create_interconnect

- **Route**: `POST /#CreateInterconnect`
- **Auth**: `sigv4`
- **Signature**: `def create_interconnect(x_amz_target: XAmzTargetCreateInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInterconnectErrorBody]`
- **Error**: `CreateInterconnectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInterconnectOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_interconnect.py` |
| `CreateInterconnectErrorBody` | `amazon_direct_connect/errors/create_interconnect_error.py` |

### client.aws_direct_connect.create_lag

- **Route**: `POST /#CreateLag`
- **Auth**: `sigv4`
- **Signature**: `def create_lag(x_amz_target: XAmzTargetCreateLagOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLagErrorBody]`
- **Error**: `CreateLagErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLagOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_lag.py` |
| `CreateLagErrorBody` | `amazon_direct_connect/errors/create_lag_error.py` |

### client.aws_direct_connect.create_private_virtual_interface

- **Route**: `POST /#CreatePrivateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def create_private_virtual_interface(x_amz_target: XAmzTargetCreatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePrivateVirtualInterfaceErrorBody]`
- **Error**: `CreatePrivateVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePrivateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_private_virtual_interface.py` |
| `CreatePrivateVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/create_private_virtual_interface_error.py` |

### client.aws_direct_connect.create_public_virtual_interface

- **Route**: `POST /#CreatePublicVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def create_public_virtual_interface(x_amz_target: XAmzTargetCreatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePublicVirtualInterfaceErrorBody]`
- **Error**: `CreatePublicVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePublicVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_public_virtual_interface.py` |
| `CreatePublicVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/create_public_virtual_interface_error.py` |

### client.aws_direct_connect.create_transit_virtual_interface

- **Route**: `POST /#CreateTransitVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def create_transit_virtual_interface(x_amz_target: XAmzTargetCreateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTransitVirtualInterfaceErrorBody]`
- **Error**: `CreateTransitVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTransitVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_create_transit_virtual_interface.py` |
| `CreateTransitVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/create_transit_virtual_interface_error.py` |

### client.aws_direct_connect.delete_bgp_peer

- **Route**: `POST /#DeleteBGPPeer`
- **Auth**: `sigv4`
- **Signature**: `def delete_bgp_peer(x_amz_target: XAmzTargetDeleteBgpPeerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBgpPeerErrorBody]`
- **Error**: `DeleteBgpPeerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBgpPeerOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_bgp_peer.py` |
| `DeleteBgpPeerErrorBody` | `amazon_direct_connect/errors/delete_bgp_peer_error.py` |

### client.aws_direct_connect.delete_connection

- **Route**: `POST /#DeleteConnection`
- **Auth**: `sigv4`
- **Signature**: `def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_connection.py` |
| `DeleteConnectionErrorBody` | `amazon_direct_connect/errors/delete_connection_error.py` |

### client.aws_direct_connect.delete_direct_connect_gateway

- **Route**: `POST /#DeleteDirectConnectGateway`
- **Auth**: `sigv4`
- **Signature**: `def delete_direct_connect_gateway(x_amz_target: XAmzTargetDeleteDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDirectConnectGatewayErrorBody]`
- **Error**: `DeleteDirectConnectGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDirectConnectGatewayOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway.py` |
| `DeleteDirectConnectGatewayErrorBody` | `amazon_direct_connect/errors/delete_direct_connect_gateway_error.py` |

### client.aws_direct_connect.delete_direct_connect_gateway_association

- **Route**: `POST /#DeleteDirectConnectGatewayAssociation`
- **Auth**: `sigv4`
- **Signature**: `def delete_direct_connect_gateway_association(x_amz_target: XAmzTargetDeleteDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDirectConnectGatewayAssociationErrorBody]`
- **Error**: `DeleteDirectConnectGatewayAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDirectConnectGatewayAssociationOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway_association.py` |
| `DeleteDirectConnectGatewayAssociationErrorBody` | `amazon_direct_connect/errors/delete_direct_connect_gateway_association_error.py` |

### client.aws_direct_connect.delete_direct_connect_gateway_association_proposal

- **Route**: `POST /#DeleteDirectConnectGatewayAssociationProposal`
- **Auth**: `sigv4`
- **Signature**: `def delete_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDirectConnectGatewayAssociationProposalErrorBody]`
- **Error**: `DeleteDirectConnectGatewayAssociationProposalErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway_association_proposal.py` |
| `DeleteDirectConnectGatewayAssociationProposalErrorBody` | `amazon_direct_connect/errors/delete_direct_connect_gateway_association_proposal_error.py` |

### client.aws_direct_connect.delete_interconnect

- **Route**: `POST /#DeleteInterconnect`
- **Auth**: `sigv4`
- **Signature**: `def delete_interconnect(x_amz_target: XAmzTargetDeleteInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInterconnectErrorBody]`
- **Error**: `DeleteInterconnectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInterconnectOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_interconnect.py` |
| `DeleteInterconnectErrorBody` | `amazon_direct_connect/errors/delete_interconnect_error.py` |

### client.aws_direct_connect.delete_lag

- **Route**: `POST /#DeleteLag`
- **Auth**: `sigv4`
- **Signature**: `def delete_lag(x_amz_target: XAmzTargetDeleteLagOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLagErrorBody]`
- **Error**: `DeleteLagErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLagOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_lag.py` |
| `DeleteLagErrorBody` | `amazon_direct_connect/errors/delete_lag_error.py` |

### client.aws_direct_connect.delete_virtual_interface

- **Route**: `POST /#DeleteVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def delete_virtual_interface(x_amz_target: XAmzTargetDeleteVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVirtualInterfaceErrorBody]`
- **Error**: `DeleteVirtualInterfaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_delete_virtual_interface.py` |
| `DeleteVirtualInterfaceErrorBody` | `amazon_direct_connect/errors/delete_virtual_interface_error.py` |

### client.aws_direct_connect.describe_connection_loa

- **Route**: `POST /#DescribeConnectionLoa`
- **Auth**: `sigv4`
- **Signature**: `def describe_connection_loa(x_amz_target: XAmzTargetDescribeConnectionLoaOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConnectionLoaErrorBody]`
- **Error**: `DescribeConnectionLoaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConnectionLoaOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_connection_loa.py` |
| `DescribeConnectionLoaErrorBody` | `amazon_direct_connect/errors/describe_connection_loa_error.py` |

### client.aws_direct_connect.describe_connections

- **Route**: `POST /#DescribeConnections`
- **Auth**: `sigv4`
- **Signature**: `def describe_connections(x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConnectionsErrorBody]`
- **Error**: `DescribeConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConnectionsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_connections.py` |
| `DescribeConnectionsErrorBody` | `amazon_direct_connect/errors/describe_connections_error.py` |

### client.aws_direct_connect.describe_connections_on_interconnect

- **Route**: `POST /#DescribeConnectionsOnInterconnect`
- **Auth**: `sigv4`
- **Signature**: `def describe_connections_on_interconnect(x_amz_target: XAmzTargetDescribeConnectionsOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConnectionsOnInterconnectErrorBody]`
- **Error**: `DescribeConnectionsOnInterconnectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConnectionsOnInterconnectOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_connections_on_interconnect.py` |
| `DescribeConnectionsOnInterconnectErrorBody` | `amazon_direct_connect/errors/describe_connections_on_interconnect_error.py` |

### client.aws_direct_connect.describe_customer_metadata

- **Route**: `POST /#DescribeCustomerMetadata`
- **Auth**: `sigv4`
- **Signature**: `def describe_customer_metadata(x_amz_target: XAmzTargetDescribeCustomerMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCustomerMetadataErrorBody]`
- **Error**: `DescribeCustomerMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCustomerMetadataOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_customer_metadata.py` |
| `DescribeCustomerMetadataErrorBody` | `amazon_direct_connect/errors/describe_customer_metadata_error.py` |

### client.aws_direct_connect.describe_direct_connect_gateway_association_proposals

- **Route**: `POST /#DescribeDirectConnectGatewayAssociationProposals`
- **Auth**: `sigv4`
- **Signature**: `def describe_direct_connect_gateway_association_proposals(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectConnectGatewayAssociationProposalsErrorBody]`
- **Error**: `DescribeDirectConnectGatewayAssociationProposalsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_association_proposals.py` |
| `DescribeDirectConnectGatewayAssociationProposalsErrorBody` | `amazon_direct_connect/errors/describe_direct_connect_gateway_association_proposals_error.py` |

### client.aws_direct_connect.describe_direct_connect_gateway_associations

- **Route**: `POST /#DescribeDirectConnectGatewayAssociations`
- **Auth**: `sigv4`
- **Signature**: `def describe_direct_connect_gateway_associations(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectConnectGatewayAssociationsErrorBody]`
- **Error**: `DescribeDirectConnectGatewayAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_associations.py` |
| `DescribeDirectConnectGatewayAssociationsErrorBody` | `amazon_direct_connect/errors/describe_direct_connect_gateway_associations_error.py` |

### client.aws_direct_connect.describe_direct_connect_gateway_attachments

- **Route**: `POST /#DescribeDirectConnectGatewayAttachments`
- **Auth**: `sigv4`
- **Signature**: `def describe_direct_connect_gateway_attachments(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectConnectGatewayAttachmentsErrorBody]`
- **Error**: `DescribeDirectConnectGatewayAttachmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_attachments.py` |
| `DescribeDirectConnectGatewayAttachmentsErrorBody` | `amazon_direct_connect/errors/describe_direct_connect_gateway_attachments_error.py` |

### client.aws_direct_connect.describe_direct_connect_gateways

- **Route**: `POST /#DescribeDirectConnectGateways`
- **Auth**: `sigv4`
- **Signature**: `def describe_direct_connect_gateways(x_amz_target: XAmzTargetDescribeDirectConnectGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectConnectGatewaysErrorBody]`
- **Error**: `DescribeDirectConnectGatewaysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDirectConnectGatewaysOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateways.py` |
| `DescribeDirectConnectGatewaysErrorBody` | `amazon_direct_connect/errors/describe_direct_connect_gateways_error.py` |

### client.aws_direct_connect.describe_hosted_connections

- **Route**: `POST /#DescribeHostedConnections`
- **Auth**: `sigv4`
- **Signature**: `def describe_hosted_connections(x_amz_target: XAmzTargetDescribeHostedConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeHostedConnectionsErrorBody]`
- **Error**: `DescribeHostedConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeHostedConnectionsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_hosted_connections.py` |
| `DescribeHostedConnectionsErrorBody` | `amazon_direct_connect/errors/describe_hosted_connections_error.py` |

### client.aws_direct_connect.describe_interconnect_loa

- **Route**: `POST /#DescribeInterconnectLoa`
- **Auth**: `sigv4`
- **Signature**: `def describe_interconnect_loa(x_amz_target: XAmzTargetDescribeInterconnectLoaOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInterconnectLoaErrorBody]`
- **Error**: `DescribeInterconnectLoaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInterconnectLoaOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_interconnect_loa.py` |
| `DescribeInterconnectLoaErrorBody` | `amazon_direct_connect/errors/describe_interconnect_loa_error.py` |

### client.aws_direct_connect.describe_interconnects

- **Route**: `POST /#DescribeInterconnects`
- **Auth**: `sigv4`
- **Signature**: `def describe_interconnects(x_amz_target: XAmzTargetDescribeInterconnectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInterconnectsErrorBody]`
- **Error**: `DescribeInterconnectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInterconnectsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_interconnects.py` |
| `DescribeInterconnectsErrorBody` | `amazon_direct_connect/errors/describe_interconnects_error.py` |

### client.aws_direct_connect.describe_lags

- **Route**: `POST /#DescribeLags`
- **Auth**: `sigv4`
- **Signature**: `def describe_lags(x_amz_target: XAmzTargetDescribeLagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLagsErrorBody]`
- **Error**: `DescribeLagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLagsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_lags.py` |
| `DescribeLagsErrorBody` | `amazon_direct_connect/errors/describe_lags_error.py` |

### client.aws_direct_connect.describe_loa

- **Route**: `POST /#DescribeLoa`
- **Auth**: `sigv4`
- **Signature**: `def describe_loa(x_amz_target: XAmzTargetDescribeLoaOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoaErrorBody]`
- **Error**: `DescribeLoaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLoaOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_loa.py` |
| `DescribeLoaErrorBody` | `amazon_direct_connect/errors/describe_loa_error.py` |

### client.aws_direct_connect.describe_locations

- **Route**: `POST /#DescribeLocations`
- **Auth**: `sigv4`
- **Signature**: `def describe_locations(x_amz_target: XAmzTargetDescribeLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationsErrorBody]`
- **Error**: `DescribeLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_locations.py` |
| `DescribeLocationsErrorBody` | `amazon_direct_connect/errors/describe_locations_error.py` |

### client.aws_direct_connect.describe_router_configuration

- **Route**: `POST /#DescribeRouterConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_router_configuration(x_amz_target: XAmzTargetDescribeRouterConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRouterConfigurationErrorBody]`
- **Error**: `DescribeRouterConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRouterConfigurationOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_router_configuration.py` |
| `DescribeRouterConfigurationErrorBody` | `amazon_direct_connect/errors/describe_router_configuration_error.py` |

### client.aws_direct_connect.describe_tags

- **Route**: `POST /#DescribeTags`
- **Auth**: `sigv4`
- **Signature**: `def describe_tags(x_amz_target: XAmzTargetDescribeTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTagsErrorBody]`
- **Error**: `DescribeTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTagsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_tags.py` |
| `DescribeTagsErrorBody` | `amazon_direct_connect/errors/describe_tags_error.py` |

### client.aws_direct_connect.describe_virtual_gateways

- **Route**: `POST /#DescribeVirtualGateways`
- **Auth**: `sigv4`
- **Signature**: `def describe_virtual_gateways(x_amz_target: XAmzTargetDescribeVirtualGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeVirtualGatewaysErrorBody]`
- **Error**: `DescribeVirtualGatewaysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeVirtualGatewaysOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_virtual_gateways.py` |
| `DescribeVirtualGatewaysErrorBody` | `amazon_direct_connect/errors/describe_virtual_gateways_error.py` |

### client.aws_direct_connect.describe_virtual_interfaces

- **Route**: `POST /#DescribeVirtualInterfaces`
- **Auth**: `sigv4`
- **Signature**: `def describe_virtual_interfaces(x_amz_target: XAmzTargetDescribeVirtualInterfacesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeVirtualInterfacesErrorBody]`
- **Error**: `DescribeVirtualInterfacesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeVirtualInterfacesOrStr` | `amazon_direct_connect/models/enums/x_amz_target_describe_virtual_interfaces.py` |
| `DescribeVirtualInterfacesErrorBody` | `amazon_direct_connect/errors/describe_virtual_interfaces_error.py` |

### client.aws_direct_connect.disassociate_connection_from_lag

- **Route**: `POST /#DisassociateConnectionFromLag`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_connection_from_lag(x_amz_target: XAmzTargetDisassociateConnectionFromLagOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateConnectionFromLagErrorBody]`
- **Error**: `DisassociateConnectionFromLagErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateConnectionFromLagOrStr` | `amazon_direct_connect/models/enums/x_amz_target_disassociate_connection_from_lag.py` |
| `DisassociateConnectionFromLagErrorBody` | `amazon_direct_connect/errors/disassociate_connection_from_lag_error.py` |

### client.aws_direct_connect.disassociate_mac_sec_key

- **Route**: `POST /#DisassociateMacSecKey`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_mac_sec_key(x_amz_target: XAmzTargetDisassociateMacSecKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateMacSecKeyErrorBody]`
- **Error**: `DisassociateMacSecKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateMacSecKeyOrStr` | `amazon_direct_connect/models/enums/x_amz_target_disassociate_mac_sec_key.py` |
| `DisassociateMacSecKeyErrorBody` | `amazon_direct_connect/errors/disassociate_mac_sec_key_error.py` |

### client.aws_direct_connect.list_virtual_interface_test_history

- **Route**: `POST /#ListVirtualInterfaceTestHistory`
- **Auth**: `sigv4`
- **Signature**: `def list_virtual_interface_test_history(x_amz_target: XAmzTargetListVirtualInterfaceTestHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVirtualInterfaceTestHistoryErrorBody]`
- **Error**: `ListVirtualInterfaceTestHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVirtualInterfaceTestHistoryOrStr` | `amazon_direct_connect/models/enums/x_amz_target_list_virtual_interface_test_history.py` |
| `ListVirtualInterfaceTestHistoryErrorBody` | `amazon_direct_connect/errors/list_virtual_interface_test_history_error.py` |

### client.aws_direct_connect.start_bgp_failover_test

- **Route**: `POST /#StartBgpFailoverTest`
- **Auth**: `sigv4`
- **Signature**: `def start_bgp_failover_test(x_amz_target: XAmzTargetStartBgpFailoverTestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartBgpFailoverTestErrorBody]`
- **Error**: `StartBgpFailoverTestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartBgpFailoverTestOrStr` | `amazon_direct_connect/models/enums/x_amz_target_start_bgp_failover_test.py` |
| `StartBgpFailoverTestErrorBody` | `amazon_direct_connect/errors/start_bgp_failover_test_error.py` |

### client.aws_direct_connect.stop_bgp_failover_test

- **Route**: `POST /#StopBgpFailoverTest`
- **Auth**: `sigv4`
- **Signature**: `def stop_bgp_failover_test(x_amz_target: XAmzTargetStopBgpFailoverTestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopBgpFailoverTestErrorBody]`
- **Error**: `StopBgpFailoverTestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopBgpFailoverTestOrStr` | `amazon_direct_connect/models/enums/x_amz_target_stop_bgp_failover_test.py` |
| `StopBgpFailoverTestErrorBody` | `amazon_direct_connect/errors/stop_bgp_failover_test_error.py` |

### client.aws_direct_connect.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_direct_connect/errors/tag_resource_error.py` |

### client.aws_direct_connect.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_direct_connect/errors/untag_resource_error.py` |

### client.aws_direct_connect.update_connection

- **Route**: `POST /#UpdateConnection`
- **Auth**: `sigv4`
- **Signature**: `def update_connection(x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateConnectionErrorBody]`
- **Error**: `UpdateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_connection.py` |
| `UpdateConnectionErrorBody` | `amazon_direct_connect/errors/update_connection_error.py` |

### client.aws_direct_connect.update_direct_connect_gateway

- **Route**: `POST /#UpdateDirectConnectGateway`
- **Auth**: `sigv4`
- **Signature**: `def update_direct_connect_gateway(x_amz_target: XAmzTargetUpdateDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDirectConnectGatewayErrorBody]`
- **Error**: `UpdateDirectConnectGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDirectConnectGatewayOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_direct_connect_gateway.py` |
| `UpdateDirectConnectGatewayErrorBody` | `amazon_direct_connect/errors/update_direct_connect_gateway_error.py` |

### client.aws_direct_connect.update_direct_connect_gateway_association

- **Route**: `POST /#UpdateDirectConnectGatewayAssociation`
- **Auth**: `sigv4`
- **Signature**: `def update_direct_connect_gateway_association(x_amz_target: XAmzTargetUpdateDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDirectConnectGatewayAssociationErrorBody]`
- **Error**: `UpdateDirectConnectGatewayAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDirectConnectGatewayAssociationOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_direct_connect_gateway_association.py` |
| `UpdateDirectConnectGatewayAssociationErrorBody` | `amazon_direct_connect/errors/update_direct_connect_gateway_association_error.py` |

### client.aws_direct_connect.update_lag

- **Route**: `POST /#UpdateLag`
- **Auth**: `sigv4`
- **Signature**: `def update_lag(x_amz_target: XAmzTargetUpdateLagOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLagErrorBody]`
- **Error**: `UpdateLagErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLagOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_lag.py` |
| `UpdateLagErrorBody` | `amazon_direct_connect/errors/update_lag_error.py` |

### client.aws_direct_connect.update_virtual_interface_attributes

- **Route**: `POST /#UpdateVirtualInterfaceAttributes`
- **Auth**: `sigv4`
- **Signature**: `def update_virtual_interface_attributes(x_amz_target: XAmzTargetUpdateVirtualInterfaceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateVirtualInterfaceAttributesErrorBody]`
- **Error**: `UpdateVirtualInterfaceAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateVirtualInterfaceAttributesOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_virtual_interface_attributes.py` |
| `UpdateVirtualInterfaceAttributesErrorBody` | `amazon_direct_connect/errors/update_virtual_interface_attributes_error.py` |

