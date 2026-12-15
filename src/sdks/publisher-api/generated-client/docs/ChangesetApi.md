# publisher_client.ChangesetApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**changeset_upload_post**](ChangesetApi.md#changeset_upload_post) | **POST** /changeset/upload | 


# **changeset_upload_post**
> ChangesetUploadResultDto changeset_upload_post(x_registry_community, x_registry_changeset_key, body)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.changeset_upload_result_dto import ChangesetUploadResultDto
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
    api_instance = publisher_client.ChangesetApi(api_client)
    x_registry_community = 'x_registry_community_example' # str | 
    x_registry_changeset_key = 'x_registry_changeset_key_example' # str | 
    body = None # bytes | Registry changeset ZIP archive. Swagger sends the selected file as the raw application/zip request body.

    try:
        api_response = await api_instance.changeset_upload_post(x_registry_community, x_registry_changeset_key, body)
        print("The response of ChangesetApi->changeset_upload_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChangesetApi->changeset_upload_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_registry_community** | **str**|  | 
 **x_registry_changeset_key** | **str**|  | 
 **body** | **bytes**| Registry changeset ZIP archive. Swagger sends the selected file as the raw application/zip request body. | 

### Return type

[**ChangesetUploadResultDto**](ChangesetUploadResultDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/zip
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad Request |  -  |
**413** | Content Too Large |  -  |
**415** | Unsupported Media Type |  -  |
**502** | Bad Gateway |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

