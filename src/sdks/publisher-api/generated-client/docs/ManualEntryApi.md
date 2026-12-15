# publisher_client.ManualEntryApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**manual_entry_learning_opportunities_post**](ManualEntryApi.md#manual_entry_learning_opportunities_post) | **POST** /manual-entry/learning-opportunities | 


# **manual_entry_learning_opportunities_post**
> ManualEntryProjectCreatedDto manual_entry_learning_opportunities_post(create_learning_opportunity_manual_entry_dto=create_learning_opportunity_manual_entry_dto)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.create_learning_opportunity_manual_entry_dto import CreateLearningOpportunityManualEntryDto
from publisher_client.models.manual_entry_project_created_dto import ManualEntryProjectCreatedDto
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
    api_instance = publisher_client.ManualEntryApi(api_client)
    create_learning_opportunity_manual_entry_dto = publisher_client.CreateLearningOpportunityManualEntryDto() # CreateLearningOpportunityManualEntryDto |  (optional)

    try:
        api_response = await api_instance.manual_entry_learning_opportunities_post(create_learning_opportunity_manual_entry_dto=create_learning_opportunity_manual_entry_dto)
        print("The response of ManualEntryApi->manual_entry_learning_opportunities_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ManualEntryApi->manual_entry_learning_opportunities_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_learning_opportunity_manual_entry_dto** | [**CreateLearningOpportunityManualEntryDto**](CreateLearningOpportunityManualEntryDto.md)|  | [optional] 

### Return type

[**ManualEntryProjectCreatedDto**](ManualEntryProjectCreatedDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

