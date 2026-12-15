# iir_client.IIRApiApi

All URIs are relative to *https://localhost:44330*

Method | HTTP request | Description
------------- | ------------- | -------------
[**i_ir_api_create_challenges**](IIRApiApi.md#i_ir_api_create_challenges) | **POST** /iir-api/createChallenges | 
[**i_ir_api_federation_fetch**](IIRApiApi.md#i_ir_api_federation_fetch) | **GET** /iir-api/federationFetch | 
[**i_ir_api_get_issuer_by_did**](IIRApiApi.md#i_ir_api_get_issuer_by_did) | **GET** /iir-api/issuerByDid | 
[**i_ir_api_get_issuers**](IIRApiApi.md#i_ir_api_get_issuers) | **GET** /iir-api/issuers | 
[**i_ir_api_get_issuers_by_user**](IIRApiApi.md#i_ir_api_get_issuers_by_user) | **GET** /iir-api/users/{userId}/issuers | 
[**i_ir_api_get_organization_iir_detail**](IIRApiApi.md#i_ir_api_get_organization_iir_detail) | **GET** /iir-api/getOrganizationIIRDetail | 
[**i_ir_api_get_registry_resource**](IIRApiApi.md#i_ir_api_get_registry_resource) | **GET** /iir-api/getRegistryResource | 
[**i_ir_api_is_user_a_member**](IIRApiApi.md#i_ir_api_is_user_a_member) | **GET** /iir-api/isUserAMember/{userId} | 
[**i_ir_api_is_user_a_member_of_org**](IIRApiApi.md#i_ir_api_is_user_a_member_of_org) | **GET** /iir-api/IsUserAMemberOfOrg | 
[**i_ir_api_save_challenge_token**](IIRApiApi.md#i_ir_api_save_challenge_token) | **POST** /iir-api/saveChallengeToken | 
[**i_ir_api_submit_to_iir**](IIRApiApi.md#i_ir_api_submit_to_iir) | **POST** /iir-api/submitToIIR | 
[**i_ir_api_update_issuer**](IIRApiApi.md#i_ir_api_update_issuer) | **PUT** /iir-api/updateIssuer | 
[**i_ir_api_validate_jwt_signature**](IIRApiApi.md#i_ir_api_validate_jwt_signature) | **POST** /iir-api/validateJwt | 
[**i_ir_api_validate_key**](IIRApiApi.md#i_ir_api_validate_key) | **GET** /iir-api/validateDidKey | 
[**i_ir_api_validate_web**](IIRApiApi.md#i_ir_api_validate_web) | **GET** /iir-api/validateDidWeb | 


# **i_ir_api_create_challenges**
> object i_ir_api_create_challenges(model)

### Example


```python
import iir_client
from iir_client.models.create_challenges_request import CreateChallengesRequest
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    model = iir_client.CreateChallengesRequest() # CreateChallengesRequest | 

    try:
        api_response = await api_instance.i_ir_api_create_challenges(model)
        print("The response of IIRApiApi->i_ir_api_create_challenges:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_create_challenges: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model** | [**CreateChallengesRequest**](CreateChallengesRequest.md)|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/xml, text/xml, application/x-www-form-urlencoded
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_federation_fetch**
> object i_ir_api_federation_fetch(sub)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    sub = 'sub_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_federation_fetch(sub)
        print("The response of IIRApiApi->i_ir_api_federation_fetch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_federation_fetch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sub** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_get_issuer_by_did**
> object i_ir_api_get_issuer_by_did(did)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    did = 'did_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_get_issuer_by_did(did)
        print("The response of IIRApiApi->i_ir_api_get_issuer_by_did:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_get_issuer_by_did: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **did** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_get_issuers**
> object i_ir_api_get_issuers(page=page, page_size=page_size, keyword=keyword, task=task)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    page = 56 # int |  (optional)
    page_size = 56 # int |  (optional)
    keyword = 'keyword_example' # str |  (optional)
    task = 'task_example' # str |  (optional)

    try:
        api_response = await api_instance.i_ir_api_get_issuers(page=page, page_size=page_size, keyword=keyword, task=task)
        print("The response of IIRApiApi->i_ir_api_get_issuers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_get_issuers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] 
 **page_size** | **int**|  | [optional] 
 **keyword** | **str**|  | [optional] 
 **task** | **str**|  | [optional] 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_get_issuers_by_user**
> object i_ir_api_get_issuers_by_user(user_id, page=page, page_size=page_size, keyword=keyword, task=task)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    user_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    page = 56 # int |  (optional)
    page_size = 56 # int |  (optional)
    keyword = 'keyword_example' # str |  (optional)
    task = 'task_example' # str |  (optional)

    try:
        api_response = await api_instance.i_ir_api_get_issuers_by_user(user_id, page=page, page_size=page_size, keyword=keyword, task=task)
        print("The response of IIRApiApi->i_ir_api_get_issuers_by_user:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_get_issuers_by_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_id** | **UUID**|  | 
 **page** | **int**|  | [optional] 
 **page_size** | **int**|  | [optional] 
 **keyword** | **str**|  | [optional] 
 **task** | **str**|  | [optional] 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_get_organization_iir_detail**
> object i_ir_api_get_organization_iir_detail(ctid)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    ctid = 'ctid_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_get_organization_iir_detail(ctid)
        print("The response of IIRApiApi->i_ir_api_get_organization_iir_detail:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_get_organization_iir_detail: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_get_registry_resource**
> object i_ir_api_get_registry_resource(ctid)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    ctid = 'ctid_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_get_registry_resource(ctid)
        print("The response of IIRApiApi->i_ir_api_get_registry_resource:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_get_registry_resource: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_is_user_a_member**
> object i_ir_api_is_user_a_member(user_id, task, ctid)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    user_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    task = 'task_example' # str | 
    ctid = 'ctid_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_is_user_a_member(user_id, task, ctid)
        print("The response of IIRApiApi->i_ir_api_is_user_a_member:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_is_user_a_member: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_id** | **UUID**|  | 
 **task** | **str**|  | 
 **ctid** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_is_user_a_member_of_org**
> object i_ir_api_is_user_a_member_of_org(ctid, task)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    ctid = 'ctid_example' # str | 
    task = 'task_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_is_user_a_member_of_org(ctid, task)
        print("The response of IIRApiApi->i_ir_api_is_user_a_member_of_org:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_is_user_a_member_of_org: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ctid** | **str**|  | 
 **task** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_save_challenge_token**
> object i_ir_api_save_challenge_token(model)

### Example


```python
import iir_client
from iir_client.models.save_challenge_token_request import SaveChallengeTokenRequest
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    model = iir_client.SaveChallengeTokenRequest() # SaveChallengeTokenRequest | 

    try:
        api_response = await api_instance.i_ir_api_save_challenge_token(model)
        print("The response of IIRApiApi->i_ir_api_save_challenge_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_save_challenge_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model** | [**SaveChallengeTokenRequest**](SaveChallengeTokenRequest.md)|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/xml, text/xml, application/x-www-form-urlencoded
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_submit_to_iir**
> object i_ir_api_submit_to_iir(dto)

### Example


```python
import iir_client
from iir_client.models.pub_issuer_dto import PubIssuerDTO
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    dto = iir_client.PubIssuerDTO() # PubIssuerDTO | 

    try:
        api_response = await api_instance.i_ir_api_submit_to_iir(dto)
        print("The response of IIRApiApi->i_ir_api_submit_to_iir:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_submit_to_iir: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dto** | [**PubIssuerDTO**](PubIssuerDTO.md)|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/xml, text/xml, application/x-www-form-urlencoded
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_update_issuer**
> object i_ir_api_update_issuer(dto)

### Example


```python
import iir_client
from iir_client.models.pub_issuer_dto import PubIssuerDTO
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    dto = iir_client.PubIssuerDTO() # PubIssuerDTO | 

    try:
        api_response = await api_instance.i_ir_api_update_issuer(dto)
        print("The response of IIRApiApi->i_ir_api_update_issuer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_update_issuer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dto** | [**PubIssuerDTO**](PubIssuerDTO.md)|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/xml, text/xml, application/x-www-form-urlencoded
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_validate_jwt_signature**
> object i_ir_api_validate_jwt_signature(model)

### Example


```python
import iir_client
from iir_client.models.validate_jwt_request import ValidateJwtRequest
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    model = iir_client.ValidateJwtRequest() # ValidateJwtRequest | 

    try:
        api_response = await api_instance.i_ir_api_validate_jwt_signature(model)
        print("The response of IIRApiApi->i_ir_api_validate_jwt_signature:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_validate_jwt_signature: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **model** | [**ValidateJwtRequest**](ValidateJwtRequest.md)|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json, text/json, application/xml, text/xml, application/x-www-form-urlencoded
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_validate_key**
> object i_ir_api_validate_key(did, alg)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    did = 'did_example' # str | 
    alg = 'alg_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_validate_key(did, alg)
        print("The response of IIRApiApi->i_ir_api_validate_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_validate_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **did** | **str**|  | 
 **alg** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **i_ir_api_validate_web**
> object i_ir_api_validate_web(did)

### Example


```python
import iir_client
from iir_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://localhost:44330
# See configuration.py for a list of all supported configuration parameters.
configuration = iir_client.Configuration(
    host = "https://localhost:44330"
)


# Enter a context with an instance of the API client
async with iir_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = iir_client.IIRApiApi(api_client)
    did = 'did_example' # str | 

    try:
        api_response = await api_instance.i_ir_api_validate_web(did)
        print("The response of IIRApiApi->i_ir_api_validate_web:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IIRApiApi->i_ir_api_validate_web: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **did** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/json, application/xml, text/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

