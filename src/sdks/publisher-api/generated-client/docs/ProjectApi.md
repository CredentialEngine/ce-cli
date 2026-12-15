# publisher_client.ProjectApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**handle_publish_result**](ProjectApi.md#handle_publish_result) | **POST** /projects/{projectId}/publish/result | 
[**projects_get**](ProjectApi.md#projects_get) | **GET** /projects | 
[**projects_get_user_by_id_get**](ProjectApi.md#projects_get_user_by_id_get) | **GET** /projects/getUserById | 
[**projects_post**](ProjectApi.md#projects_post) | **POST** /projects | 
[**projects_project_id_abandon_post**](ProjectApi.md#projects_project_id_abandon_post) | **POST** /projects/{projectId}/abandon | 
[**projects_project_id_approve_post**](ProjectApi.md#projects_project_id_approve_post) | **POST** /projects/{projectId}/approve | 
[**projects_project_id_audit_get**](ProjectApi.md#projects_project_id_audit_get) | **GET** /projects/{projectId}/audit | 
[**projects_project_id_get**](ProjectApi.md#projects_project_id_get) | **GET** /projects/{projectId} | 
[**projects_project_id_iterations_delete_post**](ProjectApi.md#projects_project_id_iterations_delete_post) | **POST** /projects/{projectId}/iterations/delete | 
[**projects_project_id_iterations_get**](ProjectApi.md#projects_project_id_iterations_get) | **GET** /projects/{projectId}/iterations | 
[**projects_project_id_iterations_iteration_id_files_file_name_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_files_file_name_get) | **GET** /projects/{projectId}/iterations/{iterationId}/files/{fileName} | 
[**projects_project_id_iterations_iteration_id_files_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_files_get) | **GET** /projects/{projectId}/iterations/{iterationId}/files | 
[**projects_project_id_iterations_iteration_id_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_get) | **GET** /projects/{projectId}/iterations/{iterationId} | 
[**projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get) | **GET** /projects/{projectId}/iterations/{iterationId}/jsonld-preview/{fileName} | 
[**projects_project_id_iterations_iteration_id_validation_results_file_name_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_validation_results_file_name_get) | **GET** /projects/{projectId}/iterations/{iterationId}/validationResults/{fileName} | 
[**projects_project_id_iterations_iteration_id_validation_results_get**](ProjectApi.md#projects_project_id_iterations_iteration_id_validation_results_get) | **GET** /projects/{projectId}/iterations/{iterationId}/validationResults | 
[**projects_project_id_iterations_upload_post**](ProjectApi.md#projects_project_id_iterations_upload_post) | **POST** /projects/{projectId}/iterations/upload | 
[**projects_project_id_reviewers_get**](ProjectApi.md#projects_project_id_reviewers_get) | **GET** /projects/{projectId}/reviewers | 
[**projects_project_id_reviewers_post**](ProjectApi.md#projects_project_id_reviewers_post) | **POST** /projects/{projectId}/reviewers | 
[**projects_project_id_reviewers_user_id_delete**](ProjectApi.md#projects_project_id_reviewers_user_id_delete) | **DELETE** /projects/{projectId}/reviewers/{userId} | 
[**projects_search_users_get**](ProjectApi.md#projects_search_users_get) | **GET** /projects/searchUsers | 
[**start_publish**](ProjectApi.md#start_publish) | **POST** /projects/{projectId}/publish/start | 
[**start_transform**](ProjectApi.md#start_transform) | **POST** /projects/{projectId}/iterations/{iterationId}/transform | 
[**start_validation**](ProjectApi.md#start_validation) | **POST** /projects/{projectId}/iterations/{iterationId}/validation/start | 
[**upload_json_ld_to_project**](ProjectApi.md#upload_json_ld_to_project) | **POST** /projects/{projectId}/iterations/upload-jsonld | 


# **handle_publish_result**
> handle_publish_result(project_id, job_result_dto=job_result_dto)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.job_result_dto import JobResultDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    job_result_dto = publisher_client.JobResultDto() # JobResultDto |  (optional)

    try:
        await api_instance.handle_publish_result(project_id, job_result_dto=job_result_dto)
    except Exception as e:
        print("Exception when calling ProjectApi->handle_publish_result: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **job_result_dto** | [**JobResultDto**](JobResultDto.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_get**
> List[ProjectSummaryDto] projects_get()

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.project_summary_dto import ProjectSummaryDto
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
    api_instance = publisher_client.ProjectApi(api_client)

    try:
        api_response = await api_instance.projects_get()
        print("The response of ProjectApi->projects_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ProjectSummaryDto]**](ProjectSummaryDto.md)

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

# **projects_get_user_by_id_get**
> KeycloakUser projects_get_user_by_id_get(user_id=user_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.keycloak_user import KeycloakUser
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
    api_instance = publisher_client.ProjectApi(api_client)
    user_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)

    try:
        api_response = await api_instance.projects_get_user_by_id_get(user_id=user_id)
        print("The response of ProjectApi->projects_get_user_by_id_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_get_user_by_id_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_id** | **UUID**|  | [optional] 

### Return type

[**KeycloakUser**](KeycloakUser.md)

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

# **projects_post**
> ProjectCreatedDto projects_post(project_create_dto=project_create_dto)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.project_create_dto import ProjectCreateDto
from publisher_client.models.project_created_dto import ProjectCreatedDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_create_dto = publisher_client.ProjectCreateDto() # ProjectCreateDto |  (optional)

    try:
        api_response = await api_instance.projects_post(project_create_dto=project_create_dto)
        print("The response of ProjectApi->projects_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_create_dto** | [**ProjectCreateDto**](ProjectCreateDto.md)|  | [optional] 

### Return type

[**ProjectCreatedDto**](ProjectCreatedDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_abandon_post**
> object projects_project_id_abandon_post(project_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_abandon_post(project_id)
        print("The response of ProjectApi->projects_project_id_abandon_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_abandon_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

**object**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_approve_post**
> object projects_project_id_approve_post(project_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_approve_post(project_id)
        print("The response of ProjectApi->projects_project_id_approve_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_approve_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

**object**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_audit_get**
> List[ProjectAuditLogDto] projects_project_id_audit_get(project_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.project_audit_log_dto import ProjectAuditLogDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_audit_get(project_id)
        print("The response of ProjectApi->projects_project_id_audit_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_audit_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

[**List[ProjectAuditLogDto]**](ProjectAuditLogDto.md)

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

# **projects_project_id_get**
> ProjectDetailsDto projects_project_id_get(project_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.project_details_dto import ProjectDetailsDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_get(project_id)
        print("The response of ProjectApi->projects_project_id_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

[**ProjectDetailsDto**](ProjectDetailsDto.md)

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

# **projects_project_id_iterations_delete_post**
> IterationDetailsDto projects_project_id_iterations_delete_post(project_id, iteration_delete_dto=iteration_delete_dto)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_delete_dto import IterationDeleteDto
from publisher_client.models.iteration_details_dto import IterationDetailsDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_delete_dto = publisher_client.IterationDeleteDto() # IterationDeleteDto |  (optional)

    try:
        api_response = await api_instance.projects_project_id_iterations_delete_post(project_id, iteration_delete_dto=iteration_delete_dto)
        print("The response of ProjectApi->projects_project_id_iterations_delete_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_delete_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_delete_dto** | [**IterationDeleteDto**](IterationDeleteDto.md)|  | [optional] 

### Return type

[**IterationDetailsDto**](IterationDetailsDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_iterations_get**
> List[IterationSummaryDto] projects_project_id_iterations_get(project_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_summary_dto import IterationSummaryDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_iterations_get(project_id)
        print("The response of ProjectApi->projects_project_id_iterations_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

[**List[IterationSummaryDto]**](IterationSummaryDto.md)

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

# **projects_project_id_iterations_iteration_id_files_file_name_get**
> bytes projects_project_id_iterations_iteration_id_files_file_name_get(project_id, iteration_id, file_name)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 
    file_name = 'file_name_example' # str | 

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_files_file_name_get(project_id, iteration_id, file_name)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_files_file_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_files_file_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 
 **file_name** | **str**|  | 

### Return type

**bytes**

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

# **projects_project_id_iterations_iteration_id_files_get**
> List[IterationFileDto] projects_project_id_iterations_iteration_id_files_get(project_id, iteration_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_file_dto import IterationFileDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_files_get(project_id, iteration_id)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_files_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_files_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 

### Return type

[**List[IterationFileDto]**](IterationFileDto.md)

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

# **projects_project_id_iterations_iteration_id_get**
> IterationDetailsDto projects_project_id_iterations_iteration_id_get(project_id, iteration_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_details_dto import IterationDetailsDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_get(project_id, iteration_id)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 

### Return type

[**IterationDetailsDto**](IterationDetailsDto.md)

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

# **projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get**
> List[JsonLdItemDto] projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get(project_id, iteration_id, file_name)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.json_ld_item_dto import JsonLdItemDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 
    file_name = 'file_name_example' # str | 

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get(project_id, iteration_id, file_name)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_jsonld_preview_file_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 
 **file_name** | **str**|  | 

### Return type

[**List[JsonLdItemDto]**](JsonLdItemDto.md)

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

# **projects_project_id_iterations_iteration_id_validation_results_file_name_get**
> Dict[str, List[ValidationErrorDto]] projects_project_id_iterations_iteration_id_validation_results_file_name_get(project_id, iteration_id, file_name, limit_per_job=limit_per_job)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.validation_error_dto import ValidationErrorDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 
    file_name = 'file_name_example' # str | 
    limit_per_job = 50 # int |  (optional) (default to 50)

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_validation_results_file_name_get(project_id, iteration_id, file_name, limit_per_job=limit_per_job)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_validation_results_file_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_validation_results_file_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 
 **file_name** | **str**|  | 
 **limit_per_job** | **int**|  | [optional] [default to 50]

### Return type

**Dict[str, List[ValidationErrorDto]]**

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

# **projects_project_id_iterations_iteration_id_validation_results_get**
> object projects_project_id_iterations_iteration_id_validation_results_get(project_id, iteration_id, limit_per_file=limit_per_file)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 
    limit_per_file = 5 # int |  (optional) (default to 5)

    try:
        api_response = await api_instance.projects_project_id_iterations_iteration_id_validation_results_get(project_id, iteration_id, limit_per_file=limit_per_file)
        print("The response of ProjectApi->projects_project_id_iterations_iteration_id_validation_results_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_iteration_id_validation_results_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 
 **limit_per_file** | **int**|  | [optional] [default to 5]

### Return type

**object**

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

# **projects_project_id_iterations_upload_post**
> IterationDetailsDto projects_project_id_iterations_upload_post(project_id, files=files, classifications=classifications)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_details_dto import IterationDetailsDto
from publisher_client.models.iteration_file_classification_dto import IterationFileClassificationDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    files = None # List[bytes] |  (optional)
    classifications = [publisher_client.IterationFileClassificationDto()] # List[IterationFileClassificationDto] |  (optional)

    try:
        api_response = await api_instance.projects_project_id_iterations_upload_post(project_id, files=files, classifications=classifications)
        print("The response of ProjectApi->projects_project_id_iterations_upload_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_iterations_upload_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **files** | **List[bytes]**|  | [optional] 
 **classifications** | [**List[IterationFileClassificationDto]**](IterationFileClassificationDto.md)|  | [optional] 

### Return type

[**IterationDetailsDto**](IterationDetailsDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**409** | Conflict |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_reviewers_get**
> List[ProjectReviewerDto] projects_project_id_reviewers_get(project_id)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.project_reviewer_dto import ProjectReviewerDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 

    try:
        api_response = await api_instance.projects_project_id_reviewers_get(project_id)
        print("The response of ProjectApi->projects_project_id_reviewers_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_reviewers_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 

### Return type

[**List[ProjectReviewerDto]**](ProjectReviewerDto.md)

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

# **projects_project_id_reviewers_post**
> projects_project_id_reviewers_post(project_id, add_project_reviewer_dto=add_project_reviewer_dto)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.add_project_reviewer_dto import AddProjectReviewerDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    add_project_reviewer_dto = publisher_client.AddProjectReviewerDto() # AddProjectReviewerDto |  (optional)

    try:
        await api_instance.projects_project_id_reviewers_post(project_id, add_project_reviewer_dto=add_project_reviewer_dto)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_reviewers_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **add_project_reviewer_dto** | [**AddProjectReviewerDto**](AddProjectReviewerDto.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/*+json
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No Content |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_project_id_reviewers_user_id_delete**
> projects_project_id_reviewers_user_id_delete(project_id, user_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    user_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 

    try:
        await api_instance.projects_project_id_reviewers_user_id_delete(project_id, user_id)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_project_id_reviewers_user_id_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **user_id** | **UUID**|  | 

### Return type

void (empty response body)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No Content |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projects_search_users_get**
> List[KeycloakUser] projects_search_users_get(search=search)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.keycloak_user import KeycloakUser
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
    api_instance = publisher_client.ProjectApi(api_client)
    search = '' # str |  (optional) (default to '')

    try:
        api_response = await api_instance.projects_search_users_get(search=search)
        print("The response of ProjectApi->projects_search_users_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->projects_search_users_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**|  | [optional] [default to &#39;&#39;]

### Return type

[**List[KeycloakUser]**](KeycloakUser.md)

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

# **start_publish**
> object start_publish(project_id, iteration_id=iteration_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int |  (optional)

    try:
        api_response = await api_instance.start_publish(project_id, iteration_id=iteration_id)
        print("The response of ProjectApi->start_publish:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->start_publish: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | [optional] 

### Return type

**object**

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
**403** | Forbidden |  -  |
**409** | Conflict |  -  |
**503** | Service Unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_transform**
> object start_transform(project_id, iteration_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 

    try:
        api_response = await api_instance.start_transform(project_id, iteration_id)
        print("The response of ProjectApi->start_transform:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->start_transform: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 

### Return type

**object**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_validation**
> object start_validation(project_id, iteration_id)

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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    iteration_id = 56 # int | 

    try:
        api_response = await api_instance.start_validation(project_id, iteration_id)
        print("The response of ProjectApi->start_validation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->start_validation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **iteration_id** | **int**|  | 

### Return type

**object**

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**409** | Conflict |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_json_ld_to_project**
> IterationDetailsDto upload_json_ld_to_project(project_id, files=files)

### Example

* OAuth Authentication (oauth2):

```python
import publisher_client
from publisher_client.models.iteration_details_dto import IterationDetailsDto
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
    api_instance = publisher_client.ProjectApi(api_client)
    project_id = 56 # int | 
    files = None # List[bytes] |  (optional)

    try:
        api_response = await api_instance.upload_json_ld_to_project(project_id, files=files)
        print("The response of ProjectApi->upload_json_ld_to_project:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectApi->upload_json_ld_to_project: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **project_id** | **int**|  | 
 **files** | **List[bytes]**|  | [optional] 

### Return type

[**IterationDetailsDto**](IterationDetailsDto.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: text/plain, application/json, text/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**413** | Content Too Large |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

