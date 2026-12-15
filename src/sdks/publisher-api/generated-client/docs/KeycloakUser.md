# KeycloakUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | 
**email** | **str** |  | 
**first_name** | **str** |  | 
**last_name** | **str** |  | 
**attributes** | **Dict[str, object]** |  | [optional] 
**full_name** | **str** |  | [readonly] 
**organization** | **str** |  | 

## Example

```python
from publisher_client.models.keycloak_user import KeycloakUser

# TODO update the JSON string below
json = "{}"
# create an instance of KeycloakUser from a JSON string
keycloak_user_instance = KeycloakUser.from_json(json)
# print the JSON string representation of the object
print(KeycloakUser.to_json())

# convert the object into a dict
keycloak_user_dict = keycloak_user_instance.to_dict()
# create an instance of KeycloakUser from a dict
keycloak_user_from_dict = KeycloakUser.from_dict(keycloak_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


