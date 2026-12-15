# publisher_client.TemplatesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**templates_route_name_get**](TemplatesApi.md#templates_route_name_get) | **GET** /templates/{routeName} | 


# **templates_route_name_get**
> TemplateDto templates_route_name_get(route_name)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.template_dto import TemplateDto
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
    api_instance = publisher_client.TemplatesApi(api_client)
    route_name = 'route_name_example' # str | 

    try:
        api_response = await api_instance.templates_route_name_get(route_name)
        print("The response of TemplatesApi->templates_route_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_route_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **route_name** | **str**|  | 

### Return type

[**TemplateDto**](TemplateDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

