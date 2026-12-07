<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_direct_connect/apis/operations.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.allocate_connection_on_interconnect2

- **Route**: `POST /#AllocateConnectionOnInterconnect`
- **Auth**: `sigv4`
- **Signature**: `def allocate_connection_on_interconnect2(x_amz_target: XAmzTargetAllocateConnectionOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateConnectionOnInterconnect2ErrorBody]`
- **Error**: `AllocateConnectionOnInterconnect2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateConnectionOnInterconnectOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_connection_on_interconnect.py` |
| `AllocateConnectionOnInterconnect2ErrorBody` | `amazon_direct_connect/errors/allocate_connection_on_interconnect2_error.py` |

### client.operations.allocate_hosted_connection2

- **Route**: `POST /#AllocateHostedConnection`
- **Auth**: `sigv4`
- **Signature**: `def allocate_hosted_connection2(x_amz_target: XAmzTargetAllocateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateHostedConnection2ErrorBody]`
- **Error**: `AllocateHostedConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateHostedConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_hosted_connection.py` |
| `AllocateHostedConnection2ErrorBody` | `amazon_direct_connect/errors/allocate_hosted_connection2_error.py` |

### client.operations.allocate_private_virtual_interface2

- **Route**: `POST /#AllocatePrivateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_private_virtual_interface2(x_amz_target: XAmzTargetAllocatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocatePrivateVirtualInterface2ErrorBody]`
- **Error**: `AllocatePrivateVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocatePrivateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_private_virtual_interface.py` |
| `AllocatePrivateVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/allocate_private_virtual_interface2_error.py` |

### client.operations.allocate_public_virtual_interface2

- **Route**: `POST /#AllocatePublicVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_public_virtual_interface2(x_amz_target: XAmzTargetAllocatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocatePublicVirtualInterface2ErrorBody]`
- **Error**: `AllocatePublicVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocatePublicVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_public_virtual_interface.py` |
| `AllocatePublicVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/allocate_public_virtual_interface2_error.py` |

### client.operations.allocate_transit_virtual_interface2

- **Route**: `POST /#AllocateTransitVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def allocate_transit_virtual_interface2(x_amz_target: XAmzTargetAllocateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AllocateTransitVirtualInterface2ErrorBody]`
- **Error**: `AllocateTransitVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAllocateTransitVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_allocate_transit_virtual_interface.py` |
| `AllocateTransitVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/allocate_transit_virtual_interface2_error.py` |

### client.operations.associate_connections_to_resiliency_group

- **Route**: `POST /#AssociateConnectionsToResiliencyGroup`
- **Auth**: `sigv4`
- **Signature**: `def associate_connections_to_resiliency_group(x_amz_target: XAmzTargetAssociateConnectionsToResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateConnectionsToResiliencyGroupErrorBody]`
- **Error**: `AssociateConnectionsToResiliencyGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateConnectionsToResiliencyGroupOrStr` | `amazon_direct_connect/models/enums/x_amz_target_associate_connections_to_resiliency_group.py` |
| `AssociateConnectionsToResiliencyGroupErrorBody` | `amazon_direct_connect/errors/associate_connections_to_resiliency_group_error.py` |

### client.operations.confirm_connection2

- **Route**: `POST /#ConfirmConnection`
- **Auth**: `sigv4`
- **Signature**: `def confirm_connection2(x_amz_target: XAmzTargetConfirmConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmConnection2ErrorBody]`
- **Error**: `ConfirmConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmConnectionOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_connection.py` |
| `ConfirmConnection2ErrorBody` | `amazon_direct_connect/errors/confirm_connection2_error.py` |

### client.operations.confirm_customer_agreement2

- **Route**: `POST /#ConfirmCustomerAgreement`
- **Auth**: `sigv4`
- **Signature**: `def confirm_customer_agreement2(x_amz_target: XAmzTargetConfirmCustomerAgreementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmCustomerAgreement2ErrorBody]`
- **Error**: `ConfirmCustomerAgreement2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmCustomerAgreementOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_customer_agreement.py` |
| `ConfirmCustomerAgreement2ErrorBody` | `amazon_direct_connect/errors/confirm_customer_agreement2_error.py` |

### client.operations.confirm_private_virtual_interface2

- **Route**: `POST /#ConfirmPrivateVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_private_virtual_interface2(x_amz_target: XAmzTargetConfirmPrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmPrivateVirtualInterface2ErrorBody]`
- **Error**: `ConfirmPrivateVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmPrivateVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_private_virtual_interface.py` |
| `ConfirmPrivateVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/confirm_private_virtual_interface2_error.py` |

### client.operations.confirm_public_virtual_interface2

- **Route**: `POST /#ConfirmPublicVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_public_virtual_interface2(x_amz_target: XAmzTargetConfirmPublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmPublicVirtualInterface2ErrorBody]`
- **Error**: `ConfirmPublicVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmPublicVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_public_virtual_interface.py` |
| `ConfirmPublicVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/confirm_public_virtual_interface2_error.py` |

### client.operations.confirm_transit_virtual_interface2

- **Route**: `POST /#ConfirmTransitVirtualInterface`
- **Auth**: `sigv4`
- **Signature**: `def confirm_transit_virtual_interface2(x_amz_target: XAmzTargetConfirmTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmTransitVirtualInterface2ErrorBody]`
- **Error**: `ConfirmTransitVirtualInterface2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmTransitVirtualInterfaceOrStr` | `amazon_direct_connect/models/enums/x_amz_target_confirm_transit_virtual_interface.py` |
| `ConfirmTransitVirtualInterface2ErrorBody` | `amazon_direct_connect/errors/confirm_transit_virtual_interface2_error.py` |

### client.operations.disassociate_connections_from_resiliency_group

- **Route**: `POST /#DisassociateConnectionsFromResiliencyGroup`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_connections_from_resiliency_group(x_amz_target: XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateConnectionsFromResiliencyGroupErrorBody]`
- **Error**: `DisassociateConnectionsFromResiliencyGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr` | `amazon_direct_connect/models/enums/x_amz_target_disassociate_connections_from_resiliency_group.py` |
| `DisassociateConnectionsFromResiliencyGroupErrorBody` | `amazon_direct_connect/errors/disassociate_connections_from_resiliency_group_error.py` |

### client.operations.list_resiliency_group_associations

- **Route**: `POST /#ListResiliencyGroupAssociations`
- **Auth**: `sigv4`
- **Signature**: `def list_resiliency_group_associations(x_amz_target: XAmzTargetListResiliencyGroupAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResiliencyGroupAssociationsErrorBody]`
- **Error**: `ListResiliencyGroupAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResiliencyGroupAssociationsOrStr` | `amazon_direct_connect/models/enums/x_amz_target_list_resiliency_group_associations.py` |
| `ListResiliencyGroupAssociationsErrorBody` | `amazon_direct_connect/errors/list_resiliency_group_associations_error.py` |

### client.operations.list_virtual_interface_routes

- **Route**: `POST /#ListVirtualInterfaceRoutes`
- **Auth**: `sigv4`
- **Signature**: `def list_virtual_interface_routes(x_amz_target: XAmzTargetListVirtualInterfaceRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVirtualInterfaceRoutesErrorBody]`
- **Error**: `ListVirtualInterfaceRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVirtualInterfaceRoutesOrStr` | `amazon_direct_connect/models/enums/x_amz_target_list_virtual_interface_routes.py` |
| `ListVirtualInterfaceRoutesErrorBody` | `amazon_direct_connect/errors/list_virtual_interface_routes_error.py` |

### client.operations.update_connections_billing_mode

- **Route**: `POST /#UpdateConnectionsBillingMode`
- **Auth**: `sigv4`
- **Signature**: `def update_connections_billing_mode(x_amz_target: XAmzTargetUpdateConnectionsBillingModeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateConnectionsBillingModeErrorBody]`
- **Error**: `UpdateConnectionsBillingModeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateConnectionsBillingModeOrStr` | `amazon_direct_connect/models/enums/x_amz_target_update_connections_billing_mode.py` |
| `UpdateConnectionsBillingModeErrorBody` | `amazon_direct_connect/errors/update_connections_billing_mode_error.py` |

