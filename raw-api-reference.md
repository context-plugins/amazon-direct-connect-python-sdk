# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDirectConnectClient](amazon_direct_connect/client.py)

## AwsDirectConnect

> Source: [AwsDirectConnect](amazon_direct_connect/apis/aws_direct_connect.py)

<details>
<summary><code>def accept_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptDirectConnectGatewayAssociationProposalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a proposal request to attach a virtual private gateway or transit gateway to a Direct Connect gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.accept_direct_connect_gateway_association_proposal(
    XAmzTarget.OVERTURE_SERVICE_ACCEPT_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDirectConnectGatewayAssociationProposalErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.accept_direct_connect_gateway_association_proposal(
    XAmzTarget.OVERTURE_SERVICE_ACCEPT_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptDirectConnectGatewayAssociationProposalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_direct_connect/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AcceptDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/accept_direct_connect_gateway_association_proposal_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/accept_direct_connect_gateway_association_proposal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_connection_on_interconnect(x_amz_target: XAmzTargetAllocateConnectionOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateConnectionOnInterconnectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use AllocateHostedConnection instead. Creates a hosted connection on an interconnect. Allocates a VLAN number and a specified amount of bandwidth for use by a hosted connection on the specified interconnect. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.allocate_connection_on_interconnect(
    XAmzTargetAllocateConnectionOnInterconnect.OVERTURE_SERVICE_ALLOCATE_CONNECTION_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateConnectionOnInterconnectErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.allocate_connection_on_interconnect(
    XAmzTargetAllocateConnectionOnInterconnect.OVERTURE_SERVICE_ALLOCATE_CONNECTION_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateConnectionOnInterconnectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateConnectionOnInterconnectOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_connection_on_interconnect.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateConnectionOnInterconnectErrorBody](amazon_direct_connect/errors/allocate_connection_on_interconnect_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateConnectionOnInterconnectErrorBody](amazon_direct_connect/errors/allocate_connection_on_interconnect_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_hosted_connection(x_amz_target: XAmzTargetAllocateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateHostedConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a hosted connection on the specified interconnect or a link aggregation group (LAG) of interconnects. Allocates a VLAN number and a specified amount of capacity (bandwidth) for use by a hosted connection on the specified interconnect or LAG of interconnects. Amazon Web Services polices the hosted connection for the specified capacity and the Direct Connect Partner must also police the hosted connection for the specified capacity. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.allocate_hosted_connection(
    XAmzTargetAllocateHostedConnection.OVERTURE_SERVICE_ALLOCATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateHostedConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.allocate_hosted_connection(
    XAmzTargetAllocateHostedConnection.OVERTURE_SERVICE_ALLOCATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateHostedConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateHostedConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_hosted_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateHostedConnectionErrorBody](amazon_direct_connect/errors/allocate_hosted_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateHostedConnectionErrorBody](amazon_direct_connect/errors/allocate_hosted_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_private_virtual_interface(x_amz_target: XAmzTargetAllocatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocatePrivateVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a private virtual interface to be owned by the specified Amazon Web Services account. Virtual interfaces created using this action must be confirmed by the owner using ConfirmPrivateVirtualInterface. Until then, the virtual interface is in the Confirming state and is not available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.allocate_private_virtual_interface(
    XAmzTargetAllocatePrivateVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePrivateVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.allocate_private_virtual_interface(
    XAmzTargetAllocatePrivateVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePrivateVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocatePrivateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_private_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocatePrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_private_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocatePrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_private_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_public_virtual_interface(x_amz_target: XAmzTargetAllocatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocatePublicVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a public virtual interface to be owned by the specified Amazon Web Services account. The owner of a connection calls this function to provision a public virtual interface to be owned by the specified Amazon Web Services account. Virtual interfaces created using this function must be confirmed by the owner using ConfirmPublicVirtualInterface. Until this step has been completed, the virtual interface is in the confirming state and is not available to handle traffic. When creating an IPv6 public virtual interface, omit the Amazon address and customer address. IPv6 addresses are automatically assigned from the Amazon pool of IPv6 addresses; you cannot specify custom IPv6 addresses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.allocate_public_virtual_interface(
    XAmzTargetAllocatePublicVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePublicVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.allocate_public_virtual_interface(
    XAmzTargetAllocatePublicVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePublicVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocatePublicVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_public_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocatePublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_public_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocatePublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_public_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_transit_virtual_interface(x_amz_target: XAmzTargetAllocateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateTransitVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a transit virtual interface to be owned by the specified Amazon Web Services account. Use this type of interface to connect a transit gateway to your Direct Connect gateway. The owner of a connection provisions a transit virtual interface to be owned by the specified Amazon Web Services account. After you create a transit virtual interface, it must be confirmed by the owner using ConfirmTransitVirtualInterface. Until this step has been completed, the transit virtual interface is in the requested state and is not available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.allocate_transit_virtual_interface(
    XAmzTargetAllocateTransitVirtualInterface.OVERTURE_SERVICE_ALLOCATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateTransitVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.allocate_transit_virtual_interface(
    XAmzTargetAllocateTransitVirtualInterface.OVERTURE_SERVICE_ALLOCATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateTransitVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateTransitVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_transit_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_transit_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/allocate_transit_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_connection_with_lag(x_amz_target: XAmzTargetAssociateConnectionWithLagOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateConnectionWithLagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an existing connection with a link aggregation group (LAG). The connection is interrupted and re-established as a member of the LAG (connectivity to Amazon Web Services is interrupted). The connection must be hosted on the same Direct Connect endpoint as the LAG, and its bandwidth must match the bandwidth for the LAG. You can re-associate a connection that's currently associated with a different LAG; however, if removing the connection would cause the original LAG to fall below its setting for minimum number of operational connections, the request fails. Any virtual interfaces that are directly associated with the connection are automatically re-associated with the LAG. If the connection was originally associated with a different LAG, the virtual interfaces remain associated with the original LAG. For interconnects, any hosted connections are automatically re-associated with the LAG. If the interconnect was originally associated with a different LAG, the hosted connections remain associated with the original LAG.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.associate_connection_with_lag(
    XAmzTargetAssociateConnectionWithLag.OVERTURE_SERVICE_ASSOCIATE_CONNECTION_WITH_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectionWithLagErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.associate_connection_with_lag(
    XAmzTargetAssociateConnectionWithLag.OVERTURE_SERVICE_ASSOCIATE_CONNECTION_WITH_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectionWithLagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateConnectionWithLagOrStr](amazon_direct_connect/models/enums/x_amz_target_associate_connection_with_lag.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AssociateConnectionWithLagErrorBody](amazon_direct_connect/errors/associate_connection_with_lag_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateConnectionWithLagErrorBody](amazon_direct_connect/errors/associate_connection_with_lag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_hosted_connection(x_amz_target: XAmzTargetAssociateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateHostedConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a hosted connection and its virtual interfaces with a link aggregation group (LAG) or interconnect. If the target interconnect or LAG has an existing hosted connection with a conflicting VLAN number or IP address, the operation fails. This action temporarily interrupts the hosted connection's connectivity to Amazon Web Services as it is being migrated. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.associate_hosted_connection(
    XAmzTargetAssociateHostedConnection.OVERTURE_SERVICE_ASSOCIATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateHostedConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.associate_hosted_connection(
    XAmzTargetAssociateHostedConnection.OVERTURE_SERVICE_ASSOCIATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateHostedConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateHostedConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_associate_hosted_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AssociateHostedConnectionErrorBody](amazon_direct_connect/errors/associate_hosted_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateHostedConnectionErrorBody](amazon_direct_connect/errors/associate_hosted_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_mac_sec_key(x_amz_target: XAmzTargetAssociateMacSecKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateMacSecKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a MAC Security (MACsec) Connection Key Name (CKN)/ Connectivity Association Key (CAK) pair with a Direct Connect connection. You must supply either the secretARN, or the CKN/CAK (ckn and cak) pair in the request. For information about MAC Security (MACsec) key considerations, see MACsec pre-shared CKN/CAK key considerations in the Direct Connect User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.associate_mac_sec_key(
    XAmzTargetAssociateMacSecKey.OVERTURE_SERVICE_ASSOCIATE_MAC_SEC_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateMacSecKeyErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.associate_mac_sec_key(
    XAmzTargetAssociateMacSecKey.OVERTURE_SERVICE_ASSOCIATE_MAC_SEC_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateMacSecKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateMacSecKeyOrStr](amazon_direct_connect/models/enums/x_amz_target_associate_mac_sec_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AssociateMacSecKeyErrorBody](amazon_direct_connect/errors/associate_mac_sec_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateMacSecKeyErrorBody](amazon_direct_connect/errors/associate_mac_sec_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_virtual_interface(x_amz_target: XAmzTargetAssociateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a virtual interface with a specified link aggregation group (LAG) or connection. Connectivity to Amazon Web Services is temporarily interrupted as the virtual interface is being migrated. If the target connection or LAG has an associated virtual interface with a conflicting VLAN number or a conflicting IP address, the operation fails. Virtual interfaces associated with a hosted connection cannot be associated with a LAG; hosted connections must be migrated along with their virtual interfaces using AssociateHostedConnection. To reassociate a virtual interface to a new connection or LAG, the requester must own either the virtual interface itself or the connection to which the virtual interface is currently associated. Additionally, the requester must own the connection or LAG for the association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.associate_virtual_interface(
    XAmzTargetAssociateVirtualInterface.OVERTURE_SERVICE_ASSOCIATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.associate_virtual_interface(
    XAmzTargetAssociateVirtualInterface.OVERTURE_SERVICE_ASSOCIATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_associate_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AssociateVirtualInterfaceErrorBody](amazon_direct_connect/errors/associate_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateVirtualInterfaceErrorBody](amazon_direct_connect/errors/associate_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_connection(x_amz_target: XAmzTargetConfirmConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms the creation of the specified hosted connection on an interconnect. Upon creation, the hosted connection is initially in the Ordering state, and remains in this state until the owner confirms creation of the hosted connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.confirm_connection(
    XAmzTargetConfirmConnection.OVERTURE_SERVICE_CONFIRM_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.confirm_connection(
    XAmzTargetConfirmConnection.OVERTURE_SERVICE_CONFIRM_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmConnectionErrorBody](amazon_direct_connect/errors/confirm_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmConnectionErrorBody](amazon_direct_connect/errors/confirm_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_customer_agreement(x_amz_target: XAmzTargetConfirmCustomerAgreementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmCustomerAgreementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The confirmation of the terms of agreement when creating the connection/link aggregation group (LAG).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.confirm_customer_agreement(
    XAmzTargetConfirmCustomerAgreement.OVERTURE_SERVICE_CONFIRM_CUSTOMER_AGREEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmCustomerAgreementErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.confirm_customer_agreement(
    XAmzTargetConfirmCustomerAgreement.OVERTURE_SERVICE_CONFIRM_CUSTOMER_AGREEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmCustomerAgreementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmCustomerAgreementOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_customer_agreement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmCustomerAgreementErrorBody](amazon_direct_connect/errors/confirm_customer_agreement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmCustomerAgreementErrorBody](amazon_direct_connect/errors/confirm_customer_agreement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_private_virtual_interface(x_amz_target: XAmzTargetConfirmPrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmPrivateVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a private virtual interface created by another Amazon Web Services account. After the virtual interface owner makes this call, the virtual interface is created and attached to the specified virtual private gateway or Direct Connect gateway, and is made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.confirm_private_virtual_interface(
    XAmzTargetConfirmPrivateVirtualInterface.OVERTURE_SERVICE_CONFIRM_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPrivateVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.confirm_private_virtual_interface(
    XAmzTargetConfirmPrivateVirtualInterface.OVERTURE_SERVICE_CONFIRM_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPrivateVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmPrivateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_private_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmPrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_private_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmPrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_private_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_public_virtual_interface(x_amz_target: XAmzTargetConfirmPublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmPublicVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a public virtual interface created by another Amazon Web Services account. After the virtual interface owner makes this call, the specified virtual interface is created and made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.confirm_public_virtual_interface(
    XAmzTargetConfirmPublicVirtualInterface.OVERTURE_SERVICE_CONFIRM_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPublicVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.confirm_public_virtual_interface(
    XAmzTargetConfirmPublicVirtualInterface.OVERTURE_SERVICE_CONFIRM_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPublicVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmPublicVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_public_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmPublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_public_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmPublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_public_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_transit_virtual_interface(x_amz_target: XAmzTargetConfirmTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmTransitVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a transit virtual interface created by another Amazon Web Services account. After the owner of the transit virtual interface makes this call, the specified transit virtual interface is created and made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.confirm_transit_virtual_interface(
    XAmzTargetConfirmTransitVirtualInterface.OVERTURE_SERVICE_CONFIRM_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTransitVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.confirm_transit_virtual_interface(
    XAmzTargetConfirmTransitVirtualInterface.OVERTURE_SERVICE_CONFIRM_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTransitVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmTransitVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_transit_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_transit_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/confirm_transit_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_bgp_peer(x_amz_target: XAmzTargetCreateBgpPeerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBgpPeerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a BGP peer on the specified virtual interface. You must create a BGP peer for the corresponding address family (IPv4/IPv6) in order to access Amazon Web Services resources that also use that address family. If logical redundancy is not supported by the connection, interconnect, or LAG, the BGP peer cannot be in the same address family as an existing BGP peer on the virtual interface. When creating a IPv6 BGP peer, omit the Amazon address and customer address. IPv6 addresses are automatically assigned from the Amazon pool of IPv6 addresses; you cannot specify custom IPv6 addresses. If you let Amazon Web Services auto-assign IPv4 addresses, a /30 CIDR will be allocated from 169.254.0.0/16. Amazon Web Services does not recommend this option if you intend to use the customer router peer IP address as the source and destination for traffic. Instead you should use RFC 1918 or other addressing, and specify the address yourself. For more information about RFC 1918 see Address Allocation for Private Internets. For a public virtual interface, the Autonomous System Number (ASN) must be private or already on the allow list for the virtual interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_bgp_peer(
    XAmzTargetCreateBgpPeer.OVERTURE_SERVICE_CREATE_BGP_PEER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBgpPeerErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_bgp_peer(
    XAmzTargetCreateBgpPeer.OVERTURE_SERVICE_CREATE_BGP_PEER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBgpPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateBgpPeerOrStr](amazon_direct_connect/models/enums/x_amz_target_create_bgp_peer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateBgpPeerErrorBody](amazon_direct_connect/errors/create_bgp_peer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBgpPeerErrorBody](amazon_direct_connect/errors/create_bgp_peer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_connection(x_amz_target: XAmzTargetCreateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connection between a customer network and a specific Direct Connect location. A connection links your internal network to an Direct Connect location over a standard Ethernet fiber-optic cable. One end of the cable is connected to your router, the other to an Direct Connect router. To find the locations for your Region, use DescribeLocations. You can automatically add the new connection to a link aggregation group (LAG) by specifying a LAG ID in the request. This ensures that the new connection is allocated on the same Direct Connect endpoint that hosts the specified LAG. If there are no available ports on the endpoint, the request fails and no connection is created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_connection(
    XAmzTargetCreateConnection.OVERTURE_SERVICE_CREATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_connection(
    XAmzTargetCreateConnection.OVERTURE_SERVICE_CREATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_create_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateConnectionErrorBody](amazon_direct_connect/errors/create_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateConnectionErrorBody](amazon_direct_connect/errors/create_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_direct_connect_gateway(x_amz_target: XAmzTargetCreateDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDirectConnectGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Direct Connect gateway, which is an intermediate object that enables you to connect a set of virtual interfaces and virtual private gateways. A Direct Connect gateway is global and visible in any Amazon Web Services Region after it is created. The virtual interfaces and virtual private gateways that are connected through a Direct Connect gateway can be in different Amazon Web Services Regions. This enables you to connect to a VPC in any Region, regardless of the Region in which the virtual interfaces are located, and pass traffic between them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_direct_connect_gateway(
    XAmzTargetCreateDirectConnectGateway.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_direct_connect_gateway(
    XAmzTargetCreateDirectConnectGateway.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDirectConnectGatewayOrStr](amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateDirectConnectGatewayErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDirectConnectGatewayErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_direct_connect_gateway_association(x_amz_target: XAmzTargetCreateDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDirectConnectGatewayAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between a Direct Connect gateway and a virtual private gateway. The virtual private gateway must be attached to a VPC and must not be associated with another Direct Connect gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_direct_connect_gateway_association(
    XAmzTargetCreateDirectConnectGatewayAssociation.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAssociationErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_direct_connect_gateway_association(
    XAmzTargetCreateDirectConnectGatewayAssociation.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDirectConnectGatewayAssociationOrStr](amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDirectConnectGatewayAssociationProposalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a proposal to associate the specified virtual private gateway or transit gateway with the specified Direct Connect gateway. You can associate a Direct Connect gateway and virtual private gateway or transit gateway that is owned by any Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_direct_connect_gateway_association_proposal(
    XAmzTargetCreateDirectConnectGatewayAssociationProposal.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAssociationProposalErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_direct_connect_gateway_association_proposal(
    XAmzTargetCreateDirectConnectGatewayAssociationProposal.OVERTURE_SERVICE_CREATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAssociationProposalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDirectConnectGatewayAssociationProposalOrStr](amazon_direct_connect/models/enums/x_amz_target_create_direct_connect_gateway_association_proposal.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_association_proposal_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/create_direct_connect_gateway_association_proposal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_interconnect(x_amz_target: XAmzTargetCreateInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInterconnectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an interconnect between an Direct Connect Partner's network and a specific Direct Connect location. An interconnect is a connection that is capable of hosting other connections. The Direct Connect Partner can use an interconnect to provide Direct Connect hosted connections to customers through their own network services. Like a standard connection, an interconnect links the partner's network to an Direct Connect location over a standard Ethernet fiber-optic cable. One end is connected to the partner's router, the other to an Direct Connect router. You can automatically add the new interconnect to a link aggregation group (LAG) by specifying a LAG ID in the request. This ensures that the new interconnect is allocated on the same Direct Connect endpoint that hosts the specified LAG. If there are no available ports on the endpoint, the request fails and no interconnect is created. For each end customer, the Direct Connect Partner provisions a connection on their interconnect by calling AllocateHostedConnection. The end customer can then connect to Amazon Web Services resources by creating a virtual interface on their connection, using the VLAN assigned to them by the Direct Co

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_interconnect(
    XAmzTargetCreateInterconnect.OVERTURE_SERVICE_CREATE_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInterconnectErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_interconnect(
    XAmzTargetCreateInterconnect.OVERTURE_SERVICE_CREATE_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInterconnectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInterconnectOrStr](amazon_direct_connect/models/enums/x_amz_target_create_interconnect.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateInterconnectErrorBody](amazon_direct_connect/errors/create_interconnect_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInterconnectErrorBody](amazon_direct_connect/errors/create_interconnect_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_lag(x_amz_target: XAmzTargetCreateLagOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a link aggregation group (LAG) with the specified number of bundled physical dedicated connections between the customer network and a specific Direct Connect location. A LAG is a logical interface that uses the Link Aggregation Control Protocol (LACP) to aggregate multiple interfaces, enabling you to treat them as a single interface. All connections in a LAG must use the same bandwidth (either 1Gbps, 10Gbps, 100Gbps, or 400Gbps) and must terminate at the same Direct Connect endpoint. You can have up to 10 dedicated connections per location. Regardless of this limit, if you request more connections for the LAG than Direct Connect can allocate on a single endpoint, no LAG is created.. You can specify an existing physical dedicated connection or interconnect to include in the LAG (which counts towards the total number of connections). Doing so interrupts the current physical dedicated connection, and re-establishes them as a member of the LAG. The LAG will be created on the same Direct Connect endpoint to which the dedicated connection terminates. Any virtual interfaces associated with the dedicated connection are automatically disassociated and re-associated with the LAG. The

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_lag(XAmzTargetCreateLag.OVERTURE_SERVICE_CREATE_LAG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLagErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_lag(
    XAmzTargetCreateLag.OVERTURE_SERVICE_CREATE_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLagOrStr](amazon_direct_connect/models/enums/x_amz_target_create_lag.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateLagErrorBody](amazon_direct_connect/errors/create_lag_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLagErrorBody](amazon_direct_connect/errors/create_lag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_private_virtual_interface(x_amz_target: XAmzTargetCreatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePrivateVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a private virtual interface. A virtual interface is the VLAN that transports Direct Connect traffic. A private virtual interface can be connected to either a Direct Connect gateway or a Virtual Private Gateway (VGW). Connecting the private virtual interface to a Direct Connect gateway enables the possibility for connecting to multiple VPCs, including VPCs in different Amazon Web Services Regions. Connecting the private virtual interface to a VGW only provides access to a single VPC within the same Region. Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_private_virtual_interface(
    XAmzTargetCreatePrivateVirtualInterface.OVERTURE_SERVICE_CREATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivateVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_private_virtual_interface(
    XAmzTargetCreatePrivateVirtualInterface.OVERTURE_SERVICE_CREATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivateVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePrivateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_create_private_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreatePrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_private_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePrivateVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_private_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_public_virtual_interface(x_amz_target: XAmzTargetCreatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePublicVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a public virtual interface. A virtual interface is the VLAN that transports Direct Connect traffic. A public virtual interface supports sending traffic to public services of Amazon Web Services such as Amazon S3. When creating an IPv6 public virtual interface (addressFamily is ipv6), leave the customer and amazon address fields blank to use auto-assigned IPv6 space. Custom IPv6 addresses are not supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_public_virtual_interface(
    XAmzTargetCreatePublicVirtualInterface.OVERTURE_SERVICE_CREATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublicVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_public_virtual_interface(
    XAmzTargetCreatePublicVirtualInterface.OVERTURE_SERVICE_CREATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublicVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePublicVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_create_public_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreatePublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_public_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePublicVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_public_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_transit_virtual_interface(x_amz_target: XAmzTargetCreateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTransitVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transit virtual interface. A transit virtual interface should be used to access one or more transit gateways associated with Direct Connect gateways. A transit virtual interface enables the connection of multiple VPCs attached to a transit gateway to a Direct Connect gateway. If you associate your transit gateway with one or more Direct Connect gateways, the Autonomous System Number (ASN) used by the transit gateway and the Direct Connect gateway must be different. For example, if you use the default ASN 64512 for both your the transit gateway and Direct Connect gateway, the association request fails. A jumbo MTU value must be either 1500 or 8500. No other values will be accepted. Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.create_transit_virtual_interface(
    XAmzTargetCreateTransitVirtualInterface.OVERTURE_SERVICE_CREATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.create_transit_virtual_interface(
    XAmzTargetCreateTransitVirtualInterface.OVERTURE_SERVICE_CREATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTransitVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_create_transit_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_transit_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTransitVirtualInterfaceErrorBody](amazon_direct_connect/errors/create_transit_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_bgp_peer(x_amz_target: XAmzTargetDeleteBgpPeerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBgpPeerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified BGP peer on the specified virtual interface with the specified customer address and ASN. You cannot delete the last BGP peer from a virtual interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_bgp_peer(
    XAmzTargetDeleteBgpPeer.OVERTURE_SERVICE_DELETE_BGP_PEER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBgpPeerErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_bgp_peer(
    XAmzTargetDeleteBgpPeer.OVERTURE_SERVICE_DELETE_BGP_PEER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBgpPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBgpPeerOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_bgp_peer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteBgpPeerErrorBody](amazon_direct_connect/errors/delete_bgp_peer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBgpPeerErrorBody](amazon_direct_connect/errors/delete_bgp_peer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified connection. Deleting a connection only stops the Direct Connect port hour and data transfer charges. If you are partnering with any third parties to connect with the Direct Connect location, you must cancel your service with them separately.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.OVERTURE_SERVICE_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.OVERTURE_SERVICE_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteConnectionErrorBody](amazon_direct_connect/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](amazon_direct_connect/errors/delete_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_direct_connect_gateway(x_amz_target: XAmzTargetDeleteDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDirectConnectGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Direct Connect gateway. You must first delete all virtual interfaces that are attached to the Direct Connect gateway and disassociate all virtual private gateways associated with the Direct Connect gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway(
    XAmzTargetDeleteDirectConnectGateway.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway(
    XAmzTargetDeleteDirectConnectGateway.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDirectConnectGatewayOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteDirectConnectGatewayErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDirectConnectGatewayErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_direct_connect_gateway_association(x_amz_target: XAmzTargetDeleteDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDirectConnectGatewayAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the association between the specified Direct Connect gateway and virtual private gateway. We recommend that you specify the associationID to delete the association. Alternatively, if you own virtual gateway and a Direct Connect gateway association, you can specify the virtualGatewayId and directConnectGatewayId to delete an association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway_association(
    XAmzTargetDeleteDirectConnectGatewayAssociation.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayAssociationErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway_association(
    XAmzTargetDeleteDirectConnectGatewayAssociation.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDirectConnectGatewayAssociationOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_direct_connect_gateway_association_proposal(x_amz_target: XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDirectConnectGatewayAssociationProposalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the association proposal request between the specified Direct Connect gateway and virtual private gateway or transit gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway_association_proposal(
    XAmzTargetDeleteDirectConnectGatewayAssociationProposal.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayAssociationProposalErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_direct_connect_gateway_association_proposal(
    XAmzTargetDeleteDirectConnectGatewayAssociationProposal.OVERTURE_SERVICE_DELETE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSAL,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectConnectGatewayAssociationProposalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDirectConnectGatewayAssociationProposalOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_direct_connect_gateway_association_proposal.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_association_proposal_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDirectConnectGatewayAssociationProposalErrorBody](amazon_direct_connect/errors/delete_direct_connect_gateway_association_proposal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_interconnect(x_amz_target: XAmzTargetDeleteInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInterconnectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified interconnect. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_interconnect(
    XAmzTargetDeleteInterconnect.OVERTURE_SERVICE_DELETE_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInterconnectErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_interconnect(
    XAmzTargetDeleteInterconnect.OVERTURE_SERVICE_DELETE_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInterconnectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInterconnectOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_interconnect.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteInterconnectErrorBody](amazon_direct_connect/errors/delete_interconnect_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInterconnectErrorBody](amazon_direct_connect/errors/delete_interconnect_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_lag(x_amz_target: XAmzTargetDeleteLagOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified link aggregation group (LAG). You cannot delete a LAG if it has active virtual interfaces or hosted connections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_lag(XAmzTargetDeleteLag.OVERTURE_SERVICE_DELETE_LAG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLagErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_lag(
    XAmzTargetDeleteLag.OVERTURE_SERVICE_DELETE_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLagOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_lag.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteLagErrorBody](amazon_direct_connect/errors/delete_lag_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLagErrorBody](amazon_direct_connect/errors/delete_lag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_virtual_interface(x_amz_target: XAmzTargetDeleteVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVirtualInterfaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a virtual interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.delete_virtual_interface(
    XAmzTargetDeleteVirtualInterface.OVERTURE_SERVICE_DELETE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVirtualInterfaceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.delete_virtual_interface(
    XAmzTargetDeleteVirtualInterface.OVERTURE_SERVICE_DELETE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVirtualInterfaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteVirtualInterfaceErrorBody](amazon_direct_connect/errors/delete_virtual_interface_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVirtualInterfaceErrorBody](amazon_direct_connect/errors/delete_virtual_interface_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connection_loa(x_amz_target: XAmzTargetDescribeConnectionLoaOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConnectionLoaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use DescribeLoa instead. Gets the LOA-CFA for a connection. The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that your APN partner or service provider uses when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see Requesting Cross Connects at Direct Connect Locations in the Direct Connect User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_connection_loa(
    XAmzTargetDescribeConnectionLoa.OVERTURE_SERVICE_DESCRIBE_CONNECTION_LOA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionLoaErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_connection_loa(
    XAmzTargetDescribeConnectionLoa.OVERTURE_SERVICE_DESCRIBE_CONNECTION_LOA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionLoaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConnectionLoaOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_connection_loa.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeConnectionLoaErrorBody](amazon_direct_connect/errors/describe_connection_loa_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConnectionLoaErrorBody](amazon_direct_connect/errors/describe_connection_loa_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connections(x_amz_target: XAmzTargetDescribeConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the specified connection or all connections in this Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_connections(
    XAmzTargetDescribeConnections.OVERTURE_SERVICE_DESCRIBE_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_connections(
    XAmzTargetDescribeConnections.OVERTURE_SERVICE_DESCRIBE_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConnectionsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_connections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeConnectionsErrorBody](amazon_direct_connect/errors/describe_connections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConnectionsErrorBody](amazon_direct_connect/errors/describe_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connections_on_interconnect(x_amz_target: XAmzTargetDescribeConnectionsOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConnectionsOnInterconnectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use DescribeHostedConnections instead. Lists the connections that have been provisioned on the specified interconnect. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_connections_on_interconnect(
    XAmzTargetDescribeConnectionsOnInterconnect.OVERTURE_SERVICE_DESCRIBE_CONNECTIONS_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsOnInterconnectErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_connections_on_interconnect(
    XAmzTargetDescribeConnectionsOnInterconnect.OVERTURE_SERVICE_DESCRIBE_CONNECTIONS_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionsOnInterconnectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConnectionsOnInterconnectOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_connections_on_interconnect.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeConnectionsOnInterconnectErrorBody](amazon_direct_connect/errors/describe_connections_on_interconnect_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConnectionsOnInterconnectErrorBody](amazon_direct_connect/errors/describe_connections_on_interconnect_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_customer_metadata(x_amz_target: XAmzTargetDescribeCustomerMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCustomerMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get and view a list of customer agreements, along with their signed status and whether the customer is an NNIPartner, NNIPartnerV2, or a nonPartner.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_customer_metadata(
    XAmzTargetDescribeCustomerMetadata.OVERTURE_SERVICE_DESCRIBE_CUSTOMER_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomerMetadataErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_customer_metadata(
    XAmzTargetDescribeCustomerMetadata.OVERTURE_SERVICE_DESCRIBE_CUSTOMER_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomerMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCustomerMetadataOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_customer_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeCustomerMetadataErrorBody](amazon_direct_connect/errors/describe_customer_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCustomerMetadataErrorBody](amazon_direct_connect/errors/describe_customer_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_direct_connect_gateway_association_proposals(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectConnectGatewayAssociationProposalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more association proposals for connection between a virtual private gateway or transit gateway and a Direct Connect gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_association_proposals(
    XAmzTargetDescribeDirectConnectGatewayAssociationProposals.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSALS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAssociationProposalsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_association_proposals(
    XAmzTargetDescribeDirectConnectGatewayAssociationProposals.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATION_PROPOSALS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAssociationProposalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDirectConnectGatewayAssociationProposalsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_association_proposals.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeDirectConnectGatewayAssociationProposalsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_association_proposals_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectConnectGatewayAssociationProposalsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_association_proposals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_direct_connect_gateway_associations(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectConnectGatewayAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the associations between your Direct Connect gateways and virtual private gateways and transit gateways. You must specify one of the following: A Direct Connect gateway The response contains all virtual private gateways and transit gateways associated with the Direct Connect gateway. A virtual private gateway The response contains the Direct Connect gateway. A transit gateway The response contains the Direct Connect gateway. A Direct Connect gateway and a virtual private gateway The response contains the association between the Direct Connect gateway and virtual private gateway. A Direct Connect gateway and a transit gateway The response contains the association between the Direct Connect gateway and transit gateway. A Direct Connect gateway and a virtual private gateway The response contains the association between the Direct Connect gateway and virtual private gateway. A Direct Connect gateway association to a Cloud WAN core network The response contains the Cloud WAN core network ID that the Direct Connect gateway is associated to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_associations(
    XAmzTargetDescribeDirectConnectGatewayAssociations.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAssociationsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_associations(
    XAmzTargetDescribeDirectConnectGatewayAssociations.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDirectConnectGatewayAssociationsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeDirectConnectGatewayAssociationsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectConnectGatewayAssociationsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_direct_connect_gateway_attachments(x_amz_target: XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectConnectGatewayAttachmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the attachments between your Direct Connect gateways and virtual interfaces. You must specify a Direct Connect gateway, a virtual interface, or both. If you specify a Direct Connect gateway, the response contains all virtual interfaces attached to the Direct Connect gateway. If you specify a virtual interface, the response contains all Direct Connect gateways attached to the virtual interface. If you specify both, the response contains the attachment between the Direct Connect gateway and the virtual interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_attachments(
    XAmzTargetDescribeDirectConnectGatewayAttachments.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ATTACHMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAttachmentsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_direct_connect_gateway_attachments(
    XAmzTargetDescribeDirectConnectGatewayAttachments.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAY_ATTACHMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewayAttachmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDirectConnectGatewayAttachmentsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateway_attachments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeDirectConnectGatewayAttachmentsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_attachments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectConnectGatewayAttachmentsErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateway_attachments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_direct_connect_gateways(x_amz_target: XAmzTargetDescribeDirectConnectGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectConnectGatewaysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all your Direct Connect gateways or only the specified Direct Connect gateway. Deleted Direct Connect gateways are not returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_direct_connect_gateways(
    XAmzTargetDescribeDirectConnectGateways.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewaysErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_direct_connect_gateways(
    XAmzTargetDescribeDirectConnectGateways.OVERTURE_SERVICE_DESCRIBE_DIRECT_CONNECT_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectConnectGatewaysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDirectConnectGatewaysOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_direct_connect_gateways.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeDirectConnectGatewaysErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateways_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectConnectGatewaysErrorBody](amazon_direct_connect/errors/describe_direct_connect_gateways_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_hosted_connections(x_amz_target: XAmzTargetDescribeHostedConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeHostedConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the hosted connections that have been provisioned on the specified interconnect or link aggregation group (LAG). Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_hosted_connections(
    XAmzTargetDescribeHostedConnections.OVERTURE_SERVICE_DESCRIBE_HOSTED_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHostedConnectionsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_hosted_connections(
    XAmzTargetDescribeHostedConnections.OVERTURE_SERVICE_DESCRIBE_HOSTED_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHostedConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeHostedConnectionsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_hosted_connections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeHostedConnectionsErrorBody](amazon_direct_connect/errors/describe_hosted_connections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeHostedConnectionsErrorBody](amazon_direct_connect/errors/describe_hosted_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_interconnect_loa(x_amz_target: XAmzTargetDescribeInterconnectLoaOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInterconnectLoaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use DescribeLoa instead. Gets the LOA-CFA for the specified interconnect. The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that is used when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see Requesting Cross Connects at Direct Connect Locations in the Direct Connect User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_interconnect_loa(
    XAmzTargetDescribeInterconnectLoa.OVERTURE_SERVICE_DESCRIBE_INTERCONNECT_LOA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInterconnectLoaErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_interconnect_loa(
    XAmzTargetDescribeInterconnectLoa.OVERTURE_SERVICE_DESCRIBE_INTERCONNECT_LOA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInterconnectLoaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInterconnectLoaOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_interconnect_loa.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeInterconnectLoaErrorBody](amazon_direct_connect/errors/describe_interconnect_loa_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInterconnectLoaErrorBody](amazon_direct_connect/errors/describe_interconnect_loa_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_interconnects(x_amz_target: XAmzTargetDescribeInterconnectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInterconnectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the interconnects owned by the Amazon Web Services account or only the specified interconnect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_interconnects(
    XAmzTargetDescribeInterconnects.OVERTURE_SERVICE_DESCRIBE_INTERCONNECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInterconnectsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_interconnects(
    XAmzTargetDescribeInterconnects.OVERTURE_SERVICE_DESCRIBE_INTERCONNECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInterconnectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInterconnectsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_interconnects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeInterconnectsErrorBody](amazon_direct_connect/errors/describe_interconnects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInterconnectsErrorBody](amazon_direct_connect/errors/describe_interconnects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_lags(x_amz_target: XAmzTargetDescribeLagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all your link aggregation groups (LAG) or the specified LAG.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_lags(
    XAmzTargetDescribeLags.OVERTURE_SERVICE_DESCRIBE_LAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLagsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_lags(
    XAmzTargetDescribeLags.OVERTURE_SERVICE_DESCRIBE_LAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLagsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_lags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeLagsErrorBody](amazon_direct_connect/errors/describe_lags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLagsErrorBody](amazon_direct_connect/errors/describe_lags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_loa(x_amz_target: XAmzTargetDescribeLoaOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the LOA-CFA for a connection, interconnect, or link aggregation group (LAG). The Letter of Authorization - Connecting Facility Assignment (LOA-CFA) is a document that is used when establishing your cross connect to Amazon Web Services at the colocation facility. For more information, see Requesting Cross Connects at Direct Connect Locations in the Direct Connect User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_loa(XAmzTargetDescribeLoa.OVERTURE_SERVICE_DESCRIBE_LOA)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoaErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_loa(
    XAmzTargetDescribeLoa.OVERTURE_SERVICE_DESCRIBE_LOA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLoaOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_loa.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeLoaErrorBody](amazon_direct_connect/errors/describe_loa_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoaErrorBody](amazon_direct_connect/errors/describe_loa_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_locations(x_amz_target: XAmzTargetDescribeLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Direct Connect locations in the current Amazon Web Services Region. These are the locations that can be selected when calling CreateConnection or CreateInterconnect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_locations(
    XAmzTargetDescribeLocations.OVERTURE_SERVICE_DESCRIBE_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_locations(
    XAmzTargetDescribeLocations.OVERTURE_SERVICE_DESCRIBE_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_locations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeLocationsErrorBody](amazon_direct_connect/errors/describe_locations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationsErrorBody](amazon_direct_connect/errors/describe_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_router_configuration(x_amz_target: XAmzTargetDescribeRouterConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRouterConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Details about the router.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_router_configuration(
    XAmzTargetDescribeRouterConfiguration.OVERTURE_SERVICE_DESCRIBE_ROUTER_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRouterConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_router_configuration(
    XAmzTargetDescribeRouterConfiguration.OVERTURE_SERVICE_DESCRIBE_ROUTER_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRouterConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRouterConfigurationOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_router_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeRouterConfigurationErrorBody](amazon_direct_connect/errors/describe_router_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRouterConfigurationErrorBody](amazon_direct_connect/errors/describe_router_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tags(x_amz_target: XAmzTargetDescribeTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the tags associated with the specified Direct Connect resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_tags(
    XAmzTargetDescribeTags.OVERTURE_SERVICE_DESCRIBE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_tags(
    XAmzTargetDescribeTags.OVERTURE_SERVICE_DESCRIBE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTagsOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeTagsErrorBody](amazon_direct_connect/errors/describe_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTagsErrorBody](amazon_direct_connect/errors/describe_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_virtual_gateways(x_amz_target: XAmzTargetDescribeVirtualGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeVirtualGatewaysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use DescribeVpnGateways instead. See DescribeVPNGateways in the Amazon Elastic Compute Cloud API Reference. Lists the virtual private gateways owned by the Amazon Web Services account. You can create one or more Direct Connect private virtual interfaces linked to a virtual private gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_virtual_gateways(
    XAmzTargetDescribeVirtualGateways.OVERTURE_SERVICE_DESCRIBE_VIRTUAL_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVirtualGatewaysErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_virtual_gateways(
    XAmzTargetDescribeVirtualGateways.OVERTURE_SERVICE_DESCRIBE_VIRTUAL_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVirtualGatewaysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeVirtualGatewaysOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_virtual_gateways.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeVirtualGatewaysErrorBody](amazon_direct_connect/errors/describe_virtual_gateways_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeVirtualGatewaysErrorBody](amazon_direct_connect/errors/describe_virtual_gateways_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_virtual_interfaces(x_amz_target: XAmzTargetDescribeVirtualInterfacesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeVirtualInterfacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays all virtual interfaces for an Amazon Web Services account. Virtual interfaces deleted fewer than 15 minutes before you make the request are also returned. If you specify a connection ID, only the virtual interfaces associated with the connection are returned. If you specify a virtual interface ID, then only a single virtual interface is returned. A virtual interface (VLAN) transmits the traffic between the Direct Connect location and the customer network. If you're using an asn, the response includes the ASN value in both the asn and asnLong fields. If you're using asnLong, the response returns a value of 0 (zero) for the asn attribute because it exceeds the highest ASN value of 2,147,483,647 that it can support

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.describe_virtual_interfaces(
    XAmzTargetDescribeVirtualInterfaces.OVERTURE_SERVICE_DESCRIBE_VIRTUAL_INTERFACES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVirtualInterfacesErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.describe_virtual_interfaces(
    XAmzTargetDescribeVirtualInterfaces.OVERTURE_SERVICE_DESCRIBE_VIRTUAL_INTERFACES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVirtualInterfacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeVirtualInterfacesOrStr](amazon_direct_connect/models/enums/x_amz_target_describe_virtual_interfaces.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DescribeVirtualInterfacesErrorBody](amazon_direct_connect/errors/describe_virtual_interfaces_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeVirtualInterfacesErrorBody](amazon_direct_connect/errors/describe_virtual_interfaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_connection_from_lag(x_amz_target: XAmzTargetDisassociateConnectionFromLagOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateConnectionFromLagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a connection from a link aggregation group (LAG). The connection is interrupted and re-established as a standalone connection (the connection is not deleted; to delete the connection, use the DeleteConnection request). If the LAG has associated virtual interfaces or hosted connections, they remain associated with the LAG. A disassociated connection owned by an Direct Connect Partner is automatically converted to an interconnect. If disassociating the connection would cause the LAG to fall below its setting for minimum number of operational connections, the request fails, except when it's the last member of the LAG. If all connections are disassociated, the LAG continues to exist as an empty LAG with no physical connections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.disassociate_connection_from_lag(
    XAmzTargetDisassociateConnectionFromLag.OVERTURE_SERVICE_DISASSOCIATE_CONNECTION_FROM_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectionFromLagErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.disassociate_connection_from_lag(
    XAmzTargetDisassociateConnectionFromLag.OVERTURE_SERVICE_DISASSOCIATE_CONNECTION_FROM_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectionFromLagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateConnectionFromLagOrStr](amazon_direct_connect/models/enums/x_amz_target_disassociate_connection_from_lag.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DisassociateConnectionFromLagErrorBody](amazon_direct_connect/errors/disassociate_connection_from_lag_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateConnectionFromLagErrorBody](amazon_direct_connect/errors/disassociate_connection_from_lag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_mac_sec_key(x_amz_target: XAmzTargetDisassociateMacSecKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateMacSecKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a MAC Security (MACsec) security key and a Direct Connect connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.disassociate_mac_sec_key(
    XAmzTargetDisassociateMacSecKey.OVERTURE_SERVICE_DISASSOCIATE_MAC_SEC_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMacSecKeyErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.disassociate_mac_sec_key(
    XAmzTargetDisassociateMacSecKey.OVERTURE_SERVICE_DISASSOCIATE_MAC_SEC_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMacSecKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateMacSecKeyOrStr](amazon_direct_connect/models/enums/x_amz_target_disassociate_mac_sec_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DisassociateMacSecKeyErrorBody](amazon_direct_connect/errors/disassociate_mac_sec_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateMacSecKeyErrorBody](amazon_direct_connect/errors/disassociate_mac_sec_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_virtual_interface_test_history(x_amz_target: XAmzTargetListVirtualInterfaceTestHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListVirtualInterfaceTestHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the virtual interface failover test history.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.list_virtual_interface_test_history(
    XAmzTargetListVirtualInterfaceTestHistory.OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_TEST_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVirtualInterfaceTestHistoryErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.list_virtual_interface_test_history(
    XAmzTargetListVirtualInterfaceTestHistory.OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_TEST_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVirtualInterfaceTestHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVirtualInterfaceTestHistoryOrStr](amazon_direct_connect/models/enums/x_amz_target_list_virtual_interface_test_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ListVirtualInterfaceTestHistoryErrorBody](amazon_direct_connect/errors/list_virtual_interface_test_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListVirtualInterfaceTestHistoryErrorBody](amazon_direct_connect/errors/list_virtual_interface_test_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_bgp_failover_test(x_amz_target: XAmzTargetStartBgpFailoverTestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartBgpFailoverTestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the virtual interface failover test that verifies your configuration meets your resiliency requirements by placing the BGP peering session in the DOWN state. You can then send traffic to verify that there are no outages. You can run the test on public, private, transit, and hosted virtual interfaces. You can use ListVirtualInterfaceTestHistory to view the virtual interface test history. If you need to stop the test before the test interval completes, use StopBgpFailoverTest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.start_bgp_failover_test(
    XAmzTargetStartBgpFailoverTest.OVERTURE_SERVICE_START_BGP_FAILOVER_TEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBgpFailoverTestErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.start_bgp_failover_test(
    XAmzTargetStartBgpFailoverTest.OVERTURE_SERVICE_START_BGP_FAILOVER_TEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBgpFailoverTestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartBgpFailoverTestOrStr](amazon_direct_connect/models/enums/x_amz_target_start_bgp_failover_test.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [StartBgpFailoverTestErrorBody](amazon_direct_connect/errors/start_bgp_failover_test_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartBgpFailoverTestErrorBody](amazon_direct_connect/errors/start_bgp_failover_test_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_bgp_failover_test(x_amz_target: XAmzTargetStopBgpFailoverTestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopBgpFailoverTestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the virtual interface failover test.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.stop_bgp_failover_test(
    XAmzTargetStopBgpFailoverTest.OVERTURE_SERVICE_STOP_BGP_FAILOVER_TEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopBgpFailoverTestErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.stop_bgp_failover_test(
    XAmzTargetStopBgpFailoverTest.OVERTURE_SERVICE_STOP_BGP_FAILOVER_TEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopBgpFailoverTestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopBgpFailoverTestOrStr](amazon_direct_connect/models/enums/x_amz_target_stop_bgp_failover_test.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [StopBgpFailoverTestErrorBody](amazon_direct_connect/errors/stop_bgp_failover_test_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopBgpFailoverTestErrorBody](amazon_direct_connect/errors/stop_bgp_failover_test_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified Direct Connect resource. Each resource can have a maximum of 50 tags. Each tag consists of a key and an optional value. If a tag with the same key is already associated with the resource, this action updates its value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.tag_resource(XAmzTargetTagResource.OVERTURE_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.tag_resource(
    XAmzTargetTagResource.OVERTURE_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_direct_connect/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [TagResourceErrorBody](amazon_direct_connect/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_direct_connect/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified Direct Connect resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.untag_resource(
    XAmzTargetUntagResource.OVERTURE_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.untag_resource(
    XAmzTargetUntagResource.OVERTURE_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_direct_connect/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_direct_connect/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_direct_connect/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connection(x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Direct Connect connection configuration. You can update the following parameters for a connection: The connection name The connection's MAC Security (MACsec) encryption mode.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.update_connection(
    XAmzTargetUpdateConnection.OVERTURE_SERVICE_UPDATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.update_connection(
    XAmzTargetUpdateConnection.OVERTURE_SERVICE_UPDATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_update_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateConnectionErrorBody](amazon_direct_connect/errors/update_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateConnectionErrorBody](amazon_direct_connect/errors/update_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_direct_connect_gateway(x_amz_target: XAmzTargetUpdateDirectConnectGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDirectConnectGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name of a current Direct Connect gateway.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.update_direct_connect_gateway(
    XAmzTargetUpdateDirectConnectGateway.OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.update_direct_connect_gateway(
    XAmzTargetUpdateDirectConnectGateway.OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDirectConnectGatewayOrStr](amazon_direct_connect/models/enums/x_amz_target_update_direct_connect_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateDirectConnectGatewayErrorBody](amazon_direct_connect/errors/update_direct_connect_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDirectConnectGatewayErrorBody](amazon_direct_connect/errors/update_direct_connect_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_direct_connect_gateway_association(x_amz_target: XAmzTargetUpdateDirectConnectGatewayAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDirectConnectGatewayAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified attributes of the Direct Connect gateway association. Add or remove prefixes from the association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.update_direct_connect_gateway_association(
    XAmzTargetUpdateDirectConnectGatewayAssociation.OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayAssociationErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.update_direct_connect_gateway_association(
    XAmzTargetUpdateDirectConnectGatewayAssociation.OVERTURE_SERVICE_UPDATE_DIRECT_CONNECT_GATEWAY_ASSOCIATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDirectConnectGatewayAssociationOrStr](amazon_direct_connect/models/enums/x_amz_target_update_direct_connect_gateway_association.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/update_direct_connect_gateway_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDirectConnectGatewayAssociationErrorBody](amazon_direct_connect/errors/update_direct_connect_gateway_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_lag(x_amz_target: XAmzTargetUpdateLagOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the attributes of the specified link aggregation group (LAG). You can update the following LAG attributes: The name of the LAG. The value for the minimum number of connections that must be operational for the LAG itself to be operational. The LAG's MACsec encryption mode. Amazon Web Services assigns this value to each connection which is part of the LAG. The tags If you adjust the threshold value for the minimum number of operational connections, ensure that the new value does not cause the LAG to fall below the threshold and become non-operational.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.update_lag(XAmzTargetUpdateLag.OVERTURE_SERVICE_UPDATE_LAG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLagErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.update_lag(
    XAmzTargetUpdateLag.OVERTURE_SERVICE_UPDATE_LAG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLagOrStr](amazon_direct_connect/models/enums/x_amz_target_update_lag.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateLagErrorBody](amazon_direct_connect/errors/update_lag_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLagErrorBody](amazon_direct_connect/errors/update_lag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_virtual_interface_attributes(x_amz_target: XAmzTargetUpdateVirtualInterfaceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateVirtualInterfaceAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified attributes of the specified virtual private interface. Setting the MTU of a virtual interface to 8500 (jumbo frames) can cause an update to the underlying physical connection if it wasn't updated to support jumbo frames. Updating the connection disrupts network connectivity for all virtual interfaces associated with the connection for up to 30 seconds. To check whether your connection supports jumbo frames, call DescribeConnections. To check whether your virtual interface supports jumbo frames, call DescribeVirtualInterfaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_direct_connect.with_raw_response.update_virtual_interface_attributes(
    XAmzTargetUpdateVirtualInterfaceAttributes.OVERTURE_SERVICE_UPDATE_VIRTUAL_INTERFACE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVirtualInterfaceAttributesErrorBody
```

**Async**

```python
result = await async_client.aws_direct_connect.with_raw_response.update_virtual_interface_attributes(
    XAmzTargetUpdateVirtualInterfaceAttributes.OVERTURE_SERVICE_UPDATE_VIRTUAL_INTERFACE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVirtualInterfaceAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateVirtualInterfaceAttributesOrStr](amazon_direct_connect/models/enums/x_amz_target_update_virtual_interface_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateVirtualInterfaceAttributesErrorBody](amazon_direct_connect/errors/update_virtual_interface_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateVirtualInterfaceAttributesErrorBody](amazon_direct_connect/errors/update_virtual_interface_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_direct_connect/apis/operations.py)

<details>
<summary><code>def allocate_connection_on_interconnect2(x_amz_target: XAmzTargetAllocateConnectionOnInterconnectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateConnectionOnInterconnect2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated. Use AllocateHostedConnection instead. Creates a hosted connection on an interconnect. Allocates a VLAN number and a specified amount of bandwidth for use by a hosted connection on the specified interconnect. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_connection_on_interconnect2(
    XAmzTargetAllocateConnectionOnInterconnect.OVERTURE_SERVICE_ALLOCATE_CONNECTION_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateConnectionOnInterconnect2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_connection_on_interconnect2(
    XAmzTargetAllocateConnectionOnInterconnect.OVERTURE_SERVICE_ALLOCATE_CONNECTION_ON_INTERCONNECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateConnectionOnInterconnect2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateConnectionOnInterconnectOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_connection_on_interconnect.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateConnectionOnInterconnect2ErrorBody](amazon_direct_connect/errors/allocate_connection_on_interconnect2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateConnectionOnInterconnect2ErrorBody](amazon_direct_connect/errors/allocate_connection_on_interconnect2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_hosted_connection2(x_amz_target: XAmzTargetAllocateHostedConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateHostedConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a hosted connection on the specified interconnect or a link aggregation group (LAG) of interconnects. Allocates a VLAN number and a specified amount of capacity (bandwidth) for use by a hosted connection on the specified interconnect or LAG of interconnects. Amazon Web Services polices the hosted connection for the specified capacity and the Direct Connect Partner must also police the hosted connection for the specified capacity. Intended for use by Direct Connect Partners only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_hosted_connection2(
    XAmzTargetAllocateHostedConnection.OVERTURE_SERVICE_ALLOCATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateHostedConnection2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_hosted_connection2(
    XAmzTargetAllocateHostedConnection.OVERTURE_SERVICE_ALLOCATE_HOSTED_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateHostedConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateHostedConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_hosted_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateHostedConnection2ErrorBody](amazon_direct_connect/errors/allocate_hosted_connection2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateHostedConnection2ErrorBody](amazon_direct_connect/errors/allocate_hosted_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_private_virtual_interface2(x_amz_target: XAmzTargetAllocatePrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocatePrivateVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a private virtual interface to be owned by the specified Amazon Web Services account. Virtual interfaces created using this action must be confirmed by the owner using ConfirmPrivateVirtualInterface. Until then, the virtual interface is in the Confirming state and is not available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_private_virtual_interface2(
    XAmzTargetAllocatePrivateVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePrivateVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_private_virtual_interface2(
    XAmzTargetAllocatePrivateVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePrivateVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocatePrivateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_private_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocatePrivateVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_private_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocatePrivateVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_private_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_public_virtual_interface2(x_amz_target: XAmzTargetAllocatePublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocatePublicVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a public virtual interface to be owned by the specified Amazon Web Services account. The owner of a connection calls this function to provision a public virtual interface to be owned by the specified Amazon Web Services account. Virtual interfaces created using this function must be confirmed by the owner using ConfirmPublicVirtualInterface. Until this step has been completed, the virtual interface is in the confirming state and is not available to handle traffic. When creating an IPv6 public virtual interface, omit the Amazon address and customer address. IPv6 addresses are automatically assigned from the Amazon pool of IPv6 addresses; you cannot specify custom IPv6 addresses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_public_virtual_interface2(
    XAmzTargetAllocatePublicVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePublicVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_public_virtual_interface2(
    XAmzTargetAllocatePublicVirtualInterface.OVERTURE_SERVICE_ALLOCATE_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocatePublicVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocatePublicVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_public_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocatePublicVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_public_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocatePublicVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_public_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def allocate_transit_virtual_interface2(x_amz_target: XAmzTargetAllocateTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AllocateTransitVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a transit virtual interface to be owned by the specified Amazon Web Services account. Use this type of interface to connect a transit gateway to your Direct Connect gateway. The owner of a connection provisions a transit virtual interface to be owned by the specified Amazon Web Services account. After you create a transit virtual interface, it must be confirmed by the owner using ConfirmTransitVirtualInterface. Until this step has been completed, the transit virtual interface is in the requested state and is not available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.allocate_transit_virtual_interface2(
    XAmzTargetAllocateTransitVirtualInterface.OVERTURE_SERVICE_ALLOCATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateTransitVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.allocate_transit_virtual_interface2(
    XAmzTargetAllocateTransitVirtualInterface.OVERTURE_SERVICE_ALLOCATE_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AllocateTransitVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAllocateTransitVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_allocate_transit_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AllocateTransitVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_transit_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AllocateTransitVirtualInterface2ErrorBody](amazon_direct_connect/errors/allocate_transit_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_connections_to_resiliency_group(x_amz_target: XAmzTargetAssociateConnectionsToResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateConnectionsToResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates one or more connections with the specified resiliency group. This operation is atomic: either all of the specified connections are associated, or the operation fails and no changes are made.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_connections_to_resiliency_group(
    XAmzTargetAssociateConnectionsToResiliencyGroup.OVERTURE_SERVICE_ASSOCIATE_CONNECTIONS_TO_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectionsToResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_connections_to_resiliency_group(
    XAmzTargetAssociateConnectionsToResiliencyGroup.OVERTURE_SERVICE_ASSOCIATE_CONNECTIONS_TO_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectionsToResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateConnectionsToResiliencyGroupOrStr](amazon_direct_connect/models/enums/x_amz_target_associate_connections_to_resiliency_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [AssociateConnectionsToResiliencyGroupErrorBody](amazon_direct_connect/errors/associate_connections_to_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateConnectionsToResiliencyGroupErrorBody](amazon_direct_connect/errors/associate_connections_to_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_connection2(x_amz_target: XAmzTargetConfirmConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms the creation of the specified hosted connection on an interconnect. Upon creation, the hosted connection is initially in the Ordering state, and remains in this state until the owner confirms creation of the hosted connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_connection2(
    XAmzTargetConfirmConnection.OVERTURE_SERVICE_CONFIRM_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmConnection2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_connection2(
    XAmzTargetConfirmConnection.OVERTURE_SERVICE_CONFIRM_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmConnectionOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmConnection2ErrorBody](amazon_direct_connect/errors/confirm_connection2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmConnection2ErrorBody](amazon_direct_connect/errors/confirm_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_customer_agreement2(x_amz_target: XAmzTargetConfirmCustomerAgreementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmCustomerAgreement2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The confirmation of the terms of agreement when creating the connection/link aggregation group (LAG).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_customer_agreement2(
    XAmzTargetConfirmCustomerAgreement.OVERTURE_SERVICE_CONFIRM_CUSTOMER_AGREEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmCustomerAgreement2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_customer_agreement2(
    XAmzTargetConfirmCustomerAgreement.OVERTURE_SERVICE_CONFIRM_CUSTOMER_AGREEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmCustomerAgreement2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmCustomerAgreementOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_customer_agreement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmCustomerAgreement2ErrorBody](amazon_direct_connect/errors/confirm_customer_agreement2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmCustomerAgreement2ErrorBody](amazon_direct_connect/errors/confirm_customer_agreement2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_private_virtual_interface2(x_amz_target: XAmzTargetConfirmPrivateVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmPrivateVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a private virtual interface created by another Amazon Web Services account. After the virtual interface owner makes this call, the virtual interface is created and attached to the specified virtual private gateway or Direct Connect gateway, and is made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_private_virtual_interface2(
    XAmzTargetConfirmPrivateVirtualInterface.OVERTURE_SERVICE_CONFIRM_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPrivateVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_private_virtual_interface2(
    XAmzTargetConfirmPrivateVirtualInterface.OVERTURE_SERVICE_CONFIRM_PRIVATE_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPrivateVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmPrivateVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_private_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmPrivateVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_private_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmPrivateVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_private_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_public_virtual_interface2(x_amz_target: XAmzTargetConfirmPublicVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmPublicVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a public virtual interface created by another Amazon Web Services account. After the virtual interface owner makes this call, the specified virtual interface is created and made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_public_virtual_interface2(
    XAmzTargetConfirmPublicVirtualInterface.OVERTURE_SERVICE_CONFIRM_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPublicVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_public_virtual_interface2(
    XAmzTargetConfirmPublicVirtualInterface.OVERTURE_SERVICE_CONFIRM_PUBLIC_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmPublicVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmPublicVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_public_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmPublicVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_public_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmPublicVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_public_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_transit_virtual_interface2(x_amz_target: XAmzTargetConfirmTransitVirtualInterfaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmTransitVirtualInterface2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts ownership of a transit virtual interface created by another Amazon Web Services account. After the owner of the transit virtual interface makes this call, the specified transit virtual interface is created and made available to handle traffic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_transit_virtual_interface2(
    XAmzTargetConfirmTransitVirtualInterface.OVERTURE_SERVICE_CONFIRM_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTransitVirtualInterface2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_transit_virtual_interface2(
    XAmzTargetConfirmTransitVirtualInterface.OVERTURE_SERVICE_CONFIRM_TRANSIT_VIRTUAL_INTERFACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTransitVirtualInterface2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmTransitVirtualInterfaceOrStr](amazon_direct_connect/models/enums/x_amz_target_confirm_transit_virtual_interface.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ConfirmTransitVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_transit_virtual_interface2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmTransitVirtualInterface2ErrorBody](amazon_direct_connect/errors/confirm_transit_virtual_interface2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_connections_from_resiliency_group(x_amz_target: XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateConnectionsFromResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates one or more connections from the specified resiliency group. This operation is atomic: either all of the specified connections are disassociated, or the operation fails and no changes are made.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_connections_from_resiliency_group(
    XAmzTargetDisassociateConnectionsFromResiliencyGroup.OVERTURE_SERVICE_DISASSOCIATE_CONNECTIONS_FROM_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectionsFromResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_connections_from_resiliency_group(
    XAmzTargetDisassociateConnectionsFromResiliencyGroup.OVERTURE_SERVICE_DISASSOCIATE_CONNECTIONS_FROM_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectionsFromResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateConnectionsFromResiliencyGroupOrStr](amazon_direct_connect/models/enums/x_amz_target_disassociate_connections_from_resiliency_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DisassociateConnectionsFromResiliencyGroupErrorBody](amazon_direct_connect/errors/disassociate_connections_from_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateConnectionsFromResiliencyGroupErrorBody](amazon_direct_connect/errors/disassociate_connections_from_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resiliency_group_associations(x_amz_target: XAmzTargetListResiliencyGroupAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResiliencyGroupAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the connection associations for the specified resiliency group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resiliency_group_associations(
    XAmzTargetListResiliencyGroupAssociations.OVERTURE_SERVICE_LIST_RESILIENCY_GROUP_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResiliencyGroupAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resiliency_group_associations(
    XAmzTargetListResiliencyGroupAssociations.OVERTURE_SERVICE_LIST_RESILIENCY_GROUP_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResiliencyGroupAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResiliencyGroupAssociationsOrStr](amazon_direct_connect/models/enums/x_amz_target_list_resiliency_group_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ListResiliencyGroupAssociationsErrorBody](amazon_direct_connect/errors/list_resiliency_group_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResiliencyGroupAssociationsErrorBody](amazon_direct_connect/errors/list_resiliency_group_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_virtual_interface_routes(x_amz_target: XAmzTargetListVirtualInterfaceRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListVirtualInterfaceRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the routes for the specified virtual interface. Use the routeDirection filter to control which routes are returned: accepted: routes received from the customer network over the virtual interface. advertised: routes advertised to the customer network over the virtual interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_virtual_interface_routes(
    XAmzTargetListVirtualInterfaceRoutes.OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVirtualInterfaceRoutesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_virtual_interface_routes(
    XAmzTargetListVirtualInterfaceRoutes.OVERTURE_SERVICE_LIST_VIRTUAL_INTERFACE_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVirtualInterfaceRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVirtualInterfaceRoutesOrStr](amazon_direct_connect/models/enums/x_amz_target_list_virtual_interface_routes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ListVirtualInterfaceRoutesErrorBody](amazon_direct_connect/errors/list_virtual_interface_routes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListVirtualInterfaceRoutesErrorBody](amazon_direct_connect/errors/list_virtual_interface_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connections_billing_mode(x_amz_target: XAmzTargetUpdateConnectionsBillingModeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateConnectionsBillingModeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the billing mode for the specified Direct Connect connections. You can update the billing mode for up to 200 connections in a single request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_connections_billing_mode(
    XAmzTargetUpdateConnectionsBillingMode.OVERTURE_SERVICE_UPDATE_CONNECTIONS_BILLING_MODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionsBillingModeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_connections_billing_mode(
    XAmzTargetUpdateConnectionsBillingMode.OVERTURE_SERVICE_UPDATE_CONNECTIONS_BILLING_MODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionsBillingModeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateConnectionsBillingModeOrStr](amazon_direct_connect/models/enums/x_amz_target_update_connections_billing_mode.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateConnectionsBillingModeErrorBody](amazon_direct_connect/errors/update_connections_billing_mode_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateConnectionsBillingModeErrorBody](amazon_direct_connect/errors/update_connections_billing_mode_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResiliencyGroupApi

> Source: [ResiliencyGroupApi](amazon_direct_connect/apis/resiliency_group_api.py)

<details>
<summary><code>def create_resiliency_group(x_amz_target: XAmzTargetAwsDirectConnectResiliencyGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a resiliency group. A resiliency group lets you group Direct Connect connections together and manage them as a single unit to meet a target resiliency model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resiliency_group_api.with_raw_response.create_resiliency_group(
    XAmzTargetAwsDirectConnectResiliencyGroupApi.OVERTURE_SERVICE_CREATE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.resiliency_group_api.with_raw_response.create_resiliency_group(
    XAmzTargetAwsDirectConnectResiliencyGroupApi.OVERTURE_SERVICE_CREATE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDirectConnectResiliencyGroupApiOrStr](amazon_direct_connect/models/enums/x_amz_target_aws_direct_connect_resiliency_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [CreateResiliencyGroupErrorBody](amazon_direct_connect/errors/create_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateResiliencyGroupErrorBody](amazon_direct_connect/errors/create_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resiliency_group(x_amz_target: XAmzTargetDeleteResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified resiliency group. Deletion is asynchronous: the resiliency group transitions through the deleting state before it reaches the deleted state. The response returns the resiliency group so you can observe its current state without a subsequent GetResiliencyGroup call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resiliency_group_api.with_raw_response.delete_resiliency_group(
    XAmzTargetDeleteResiliencyGroup.OVERTURE_SERVICE_DELETE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.resiliency_group_api.with_raw_response.delete_resiliency_group(
    XAmzTargetDeleteResiliencyGroup.OVERTURE_SERVICE_DELETE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResiliencyGroupOrStr](amazon_direct_connect/models/enums/x_amz_target_delete_resiliency_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [DeleteResiliencyGroupErrorBody](amazon_direct_connect/errors/delete_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResiliencyGroupErrorBody](amazon_direct_connect/errors/delete_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resiliency_group(x_amz_target: XAmzTargetGetResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified resiliency group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resiliency_group_api.with_raw_response.get_resiliency_group(
    XAmzTargetGetResiliencyGroup.OVERTURE_SERVICE_GET_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.resiliency_group_api.with_raw_response.get_resiliency_group(
    XAmzTargetGetResiliencyGroup.OVERTURE_SERVICE_GET_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResiliencyGroupOrStr](amazon_direct_connect/models/enums/x_amz_target_get_resiliency_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [GetResiliencyGroupErrorBody](amazon_direct_connect/errors/get_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResiliencyGroupErrorBody](amazon_direct_connect/errors/get_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resiliency_groups(x_amz_target: XAmzTargetListResiliencyGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResiliencyGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the resiliency groups owned by your Amazon Web Services account in the current Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resiliency_group_api.with_raw_response.list_resiliency_groups(
    XAmzTargetListResiliencyGroups.OVERTURE_SERVICE_LIST_RESILIENCY_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResiliencyGroupsErrorBody
```

**Async**

```python
result = await async_client.resiliency_group_api.with_raw_response.list_resiliency_groups(
    XAmzTargetListResiliencyGroups.OVERTURE_SERVICE_LIST_RESILIENCY_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResiliencyGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResiliencyGroupsOrStr](amazon_direct_connect/models/enums/x_amz_target_list_resiliency_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [ListResiliencyGroupsErrorBody](amazon_direct_connect/errors/list_resiliency_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResiliencyGroupsErrorBody](amazon_direct_connect/errors/list_resiliency_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resiliency_group(x_amz_target: XAmzTargetUpdateResiliencyGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateResiliencyGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name of the specified resiliency group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resiliency_group_api.with_raw_response.update_resiliency_group(
    XAmzTargetUpdateResiliencyGroup.OVERTURE_SERVICE_UPDATE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResiliencyGroupErrorBody
```

**Async**

```python
result = await async_client.resiliency_group_api.with_raw_response.update_resiliency_group(
    XAmzTargetUpdateResiliencyGroup.OVERTURE_SERVICE_UPDATE_RESILIENCY_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResiliencyGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateResiliencyGroupOrStr](amazon_direct_connect/models/enums/x_amz_target_update_resiliency_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_direct_connect/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_direct_connect/core/results.py)&#91;None, [UpdateResiliencyGroupErrorBody](amazon_direct_connect/errors/update_resiliency_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateResiliencyGroupErrorBody](amazon_direct_connect/errors/update_resiliency_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_direct_connect/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_direct_connect/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

