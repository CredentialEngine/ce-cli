# ValidateJwtRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**jwt** | **str** |  | [optional] 
**challenge_id** | **UUID** |  | [optional] 

## Example

```python
from iir_client.models.validate_jwt_request import ValidateJwtRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ValidateJwtRequest from a JSON string
validate_jwt_request_instance = ValidateJwtRequest.from_json(json)
# print the JSON string representation of the object
print(ValidateJwtRequest.to_json())

# convert the object into a dict
validate_jwt_request_dict = validate_jwt_request_instance.to_dict()
# create an instance of ValidateJwtRequest from a dict
validate_jwt_request_from_dict = ValidateJwtRequest.from_dict(validate_jwt_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


