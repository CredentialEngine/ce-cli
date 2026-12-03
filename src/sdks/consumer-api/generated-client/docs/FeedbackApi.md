# consumer_api_client.FeedbackApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**feedback_post**](FeedbackApi.md#feedback_post) | **POST** /feedback | Submit feedback


# **feedback_post**
> FeedbackResponseDto feedback_post(application, type, description, page_url, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id, category=category, anonymous=anonymous, may_contact=may_contact, contact_email=contact_email, screenshot=screenshot)

Submit feedback

Creates an Azure DevOps Issue and notifies engineering by email.

### Example

* OAuth Authentication (oauth2-user):
* OAuth Authentication (oauth2-client-credentials):

```python
import consumer_api_client
from consumer_api_client.models.feedback_response_dto import FeedbackResponseDto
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
    api_instance = consumer_api_client.FeedbackApi(api_client)
    application = 'application_example' # str | 
    type = 'type_example' # str | 
    description = 'description_example' # str | 
    page_url = 'page_url_example' # str | 
    x_organization_ctid = 'x_organization_ctid_example' # str | Organization CTID. Optional. does not grant authorization. (optional)
    x_tenant_id = '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41' # UUID | Tenant identifier. Defaults to the configured default tenant. (optional) (default to '7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41')
    category = 'category_example' # str |  (optional)
    anonymous = True # bool |  (optional)
    may_contact = True # bool |  (optional)
    contact_email = 'contact_email_example' # str |  (optional)
    screenshot = None # bytes |  (optional)

    try:
        # Submit feedback
        api_response = await api_instance.feedback_post(application, type, description, page_url, x_organization_ctid=x_organization_ctid, x_tenant_id=x_tenant_id, category=category, anonymous=anonymous, may_contact=may_contact, contact_email=contact_email, screenshot=screenshot)
        print("The response of FeedbackApi->feedback_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FeedbackApi->feedback_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application** | **str**|  | 
 **type** | **str**|  | 
 **description** | **str**|  | 
 **page_url** | **str**|  | 
 **x_organization_ctid** | **str**| Organization CTID. Optional. does not grant authorization. | [optional] 
 **x_tenant_id** | **UUID**| Tenant identifier. Defaults to the configured default tenant. | [optional] [default to &#39;7d8ec8a7-3d67-4b9f-a928-3bb6db5f7a41&#39;]
 **category** | **str**|  | [optional] 
 **anonymous** | **bool**|  | [optional] 
 **may_contact** | **bool**|  | [optional] 
 **contact_email** | **str**|  | [optional] 
 **screenshot** | **bytes**|  | [optional] 

### Return type

[**FeedbackResponseDto**](FeedbackResponseDto.md)

### Authorization

[oauth2-user](../README.md#oauth2-user), [oauth2-client-credentials](../README.md#oauth2-client-credentials)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**413** | Content Too Large |  -  |
**502** | Bad Gateway |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

