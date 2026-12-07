# consumer_api_client.GraphApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**graph_get_graph_by_ctid**](GraphApi.md#graph_get_graph_by_ctid) | **GET** /graphs/{ctid} | 
[**graph_get_predicate_classes**](GraphApi.md#graph_get_predicate_classes) | **GET** /graphs/{ctid}/predicates/{predicate}/classes | 
[**graph_get_predicate_resources**](GraphApi.md#graph_get_predicate_resources) | **GET** /graphs/{ctid}/predicates/{predicate}/resources | 
[**graph_get_predicates**](GraphApi.md#graph_get_predicates) | **GET** /graphs/{ctid}/predicates | 


# **graph_get_graph_by_ctid**
> JsonLdGraphDto graph_get_graph_by_ctid(ctid, depth=depth, offset=offset, root_node_id=root_node_id, flatten_b_nodes=flatten_b_nodes, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)

### Example

* OAuth Authentication (oauth2-user):
* OAuth Authentication (oauth2-client-credentials):

```python
import consumer_api_client
from consumer_api_client.models.json_ld_graph_dto import JsonLdGraphDto
from consumer_api_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = consumer_api_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with consumer_api_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = consumer_api_client.GraphApi(api_client)
    ctid = 'ce-00000000-0000-0000-0000-000000000000' # str | 
    depth = 0 # int |  (optional) (default to 0)
    offset = 0 # int |  (optional) (default to 0)
    root_node_id = 'root_node_id_example' # str |  (optional)
    flatten_b_nodes = False # bool |  (optional) (default to False)
    x_organization_ctid = 'x_organization_ctid_example' # str | Organization CTID. Optional. does not grant authorization. (optional)
    x_tenant_id = '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41' # UUID | Tenant identifier. Defaults to the configured default tenant. (optional) (default to '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41')

    try:
        api_response = await api_instance.graph_get_graph_by_ctid(ctid, depth=depth, offset=offset, root_node_id=root_node_id, flatten_b_nodes=flatten_b_nodes, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)
        print("The response of GraphApi->graph_get_graph_by_ctid:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GraphApi->graph_get_graph_by_ctid: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 
 **depth** | **int**|  | [optional] [default to 0]
 **offset** | **int**|  | [optional] [default to 0]
 **root_node_id** | **str**|  | [optional] 
 **flatten_b_nodes** | **bool**|  | [optional] [default to False]
 **x_organization_ctid** | **str**| Organization CTID. Optional. does not grant authorization. | [optional] 
 **x_tenant_id** | **UUID**| Tenant identifier. Defaults to the configured default tenant. | [optional] [default to &#39;7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41&#39;]

### Return type

[**JsonLdGraphDto**](JsonLdGraphDto.md)

### Authorization

[oauth2-user](../README.md#oauth2-user), [oauth2-client-credentials](../README.md#oauth2-client-credentials)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**501** | Not Implemented |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **graph_get_predicate_classes**
> JsonLdGraphDto graph_get_predicate_classes(ctid, predicate, offset=offset, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)

### Example

* OAuth Authentication (oauth2-user):
* OAuth Authentication (oauth2-client-credentials):

```python
import consumer_api_client
from consumer_api_client.models.json_ld_graph_dto import JsonLdGraphDto
from consumer_api_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = consumer_api_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with consumer_api_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = consumer_api_client.GraphApi(api_client)
    ctid = 'ce-00000000-0000-0000-0000-000000000000' # str | 
    predicate = 'predicate_example' # str | 
    offset = 0 # int |  (optional) (default to 0)
    root_node_id = 'root_node_id_example' # str |  (optional)
    x_organization_ctid = 'x_organization_ctid_example' # str | Organization CTID. Optional. does not grant authorization. (optional)
    x_tenant_id = '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41' # UUID | Tenant identifier. Defaults to the configured default tenant. (optional) (default to '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41')

    try:
        api_response = await api_instance.graph_get_predicate_classes(ctid, predicate, offset=offset, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)
        print("The response of GraphApi->graph_get_predicate_classes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GraphApi->graph_get_predicate_classes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 
 **predicate** | **str**|  | 
 **offset** | **int**|  | [optional] [default to 0]
 **root_node_id** | **str**|  | [optional] 
 **x_organization_ctid** | **str**| Organization CTID. Optional. does not grant authorization. | [optional] 
 **x_tenant_id** | **UUID**| Tenant identifier. Defaults to the configured default tenant. | [optional] [default to &#39;7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41&#39;]

### Return type

[**JsonLdGraphDto**](JsonLdGraphDto.md)

### Authorization

[oauth2-user](../README.md#oauth2-user), [oauth2-client-credentials](../README.md#oauth2-client-credentials)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**501** | Not Implemented |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **graph_get_predicate_resources**
> JsonLdGraphDto graph_get_predicate_resources(ctid, predicate, offset=offset, class_uri=class_uri, direction=direction, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)

### Example

* OAuth Authentication (oauth2-user):
* OAuth Authentication (oauth2-client-credentials):

```python
import consumer_api_client
from consumer_api_client.models.json_ld_graph_dto import JsonLdGraphDto
from consumer_api_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = consumer_api_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with consumer_api_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = consumer_api_client.GraphApi(api_client)
    ctid = 'ce-00000000-0000-0000-0000-000000000000' # str | 
    predicate = 'predicate_example' # str | 
    offset = 0 # int |  (optional) (default to 0)
    class_uri = 'class_uri_example' # str |  (optional)
    direction = 'direction_example' # str |  (optional)
    root_node_id = 'root_node_id_example' # str |  (optional)
    x_organization_ctid = 'x_organization_ctid_example' # str | Organization CTID. Optional. does not grant authorization. (optional)
    x_tenant_id = '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41' # UUID | Tenant identifier. Defaults to the configured default tenant. (optional) (default to '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41')

    try:
        api_response = await api_instance.graph_get_predicate_resources(ctid, predicate, offset=offset, class_uri=class_uri, direction=direction, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)
        print("The response of GraphApi->graph_get_predicate_resources:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GraphApi->graph_get_predicate_resources: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 
 **predicate** | **str**|  | 
 **offset** | **int**|  | [optional] [default to 0]
 **class_uri** | **str**|  | [optional] 
 **direction** | **str**|  | [optional] 
 **root_node_id** | **str**|  | [optional] 
 **x_organization_ctid** | **str**| Organization CTID. Optional. does not grant authorization. | [optional] 
 **x_tenant_id** | **UUID**| Tenant identifier. Defaults to the configured default tenant. | [optional] [default to &#39;7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41&#39;]

### Return type

[**JsonLdGraphDto**](JsonLdGraphDto.md)

### Authorization

[oauth2-user](../README.md#oauth2-user), [oauth2-client-credentials](../README.md#oauth2-client-credentials)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**501** | Not Implemented |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **graph_get_predicates**
> JsonLdGraphDto graph_get_predicates(ctid, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)

### Example

* OAuth Authentication (oauth2-user):
* OAuth Authentication (oauth2-client-credentials):

```python
import consumer_api_client
from consumer_api_client.models.json_ld_graph_dto import JsonLdGraphDto
from consumer_api_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = consumer_api_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with consumer_api_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = consumer_api_client.GraphApi(api_client)
    ctid = 'ce-00000000-0000-0000-0000-000000000000' # str | 
    root_node_id = 'root_node_id_example' # str |  (optional)
    x_organization_ctid = 'x_organization_ctid_example' # str | Organization CTID. Optional. does not grant authorization. (optional)
    x_tenant_id = '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41' # UUID | Tenant identifier. Defaults to the configured default tenant. (optional) (default to '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41')

    try:
        api_response = await api_instance.graph_get_predicates(ctid, root_node_id=root_node_id, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id)
        print("The response of GraphApi->graph_get_predicates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GraphApi->graph_get_predicates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 
 **root_node_id** | **str**|  | [optional] 
 **x_organization_ctid** | **str**| Organization CTID. Optional. does not grant authorization. | [optional] 
 **x_tenant_id** | **UUID**| Tenant identifier. Defaults to the configured default tenant. | [optional] [default to &#39;7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41&#39;]

### Return type

[**JsonLdGraphDto**](JsonLdGraphDto.md)

### Authorization

[oauth2-user](../README.md#oauth2-user), [oauth2-client-credentials](../README.md#oauth2-client-credentials)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**404** | Not Found |  -  |
**501** | Not Implemented |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

