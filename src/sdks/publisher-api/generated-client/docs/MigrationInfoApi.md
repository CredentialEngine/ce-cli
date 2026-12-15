# publisher_client.MigrationInfoApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**migration_info_all_get**](MigrationInfoApi.md#migration_info_all_get) | **GET** /MigrationInfo/all | 
[**migration_info_applied_get**](MigrationInfoApi.md#migration_info_applied_get) | **GET** /MigrationInfo/applied | 
[**migration_info_current_get**](MigrationInfoApi.md#migration_info_current_get) | **GET** /MigrationInfo/current | 
[**migration_info_pending_get**](MigrationInfoApi.md#migration_info_pending_get) | **GET** /MigrationInfo/pending | 


# **migration_info_all_get**
> List[str] migration_info_all_get()

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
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
    api_instance = publisher_client.MigrationInfoApi(api_client)

    try:
        api_response = await api_instance.migration_info_all_get()
        print("The response of MigrationInfoApi->migration_info_all_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MigrationInfoApi->migration_info_all_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**List[str]**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_info_applied_get**
> List[str] migration_info_applied_get()

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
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
    api_instance = publisher_client.MigrationInfoApi(api_client)

    try:
        api_response = await api_instance.migration_info_applied_get()
        print("The response of MigrationInfoApi->migration_info_applied_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MigrationInfoApi->migration_info_applied_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**List[str]**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_info_current_get**
> str migration_info_current_get()

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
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
    api_instance = publisher_client.MigrationInfoApi(api_client)

    try:
        api_response = await api_instance.migration_info_current_get()
        print("The response of MigrationInfoApi->migration_info_current_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MigrationInfoApi->migration_info_current_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**str**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **migration_info_pending_get**
> List[str] migration_info_pending_get()

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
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
    api_instance = publisher_client.MigrationInfoApi(api_client)

    try:
        api_response = await api_instance.migration_info_pending_get()
        print("The response of MigrationInfoApi->migration_info_pending_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MigrationInfoApi->migration_info_pending_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**List[str]**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

