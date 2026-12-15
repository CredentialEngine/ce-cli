# publisher_client.WorkflowEventsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**workflow_events_ceops_post**](WorkflowEventsApi.md#workflow_events_ceops_post) | **POST** /workflow-events/ceops | 
[**workflow_events_publisher_post**](WorkflowEventsApi.md#workflow_events_publisher_post) | **POST** /workflow-events/publisher | 


# **workflow_events_ceops_post**
> workflow_events_ceops_post(workflow_event=workflow_event)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.workflow_event import WorkflowEvent
from publisher_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = publisher_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with publisher_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = publisher_client.WorkflowEventsApi(api_client)
    workflow_event = publisher_client.WorkflowEvent() # WorkflowEvent |  (optional)

    try:
        await api_instance.workflow_events_ceops_post(workflow_event=workflow_event)
    except Exception as e:
        print("Exception when calling WorkflowEventsApi->workflow_events_ceops_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow_event** | [**WorkflowEvent**](WorkflowEvent.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **workflow_events_publisher_post**
> workflow_events_publisher_post(workflow_event=workflow_event)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.workflow_event import WorkflowEvent
from publisher_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = publisher_client.Configuration(
    host = "http://localhost"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
async with publisher_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = publisher_client.WorkflowEventsApi(api_client)
    workflow_event = publisher_client.WorkflowEvent() # WorkflowEvent |  (optional)

    try:
        await api_instance.workflow_events_publisher_post(workflow_event=workflow_event)
    except Exception as e:
        print("Exception when calling WorkflowEventsApi->workflow_events_publisher_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow_event** | [**WorkflowEvent**](WorkflowEvent.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

