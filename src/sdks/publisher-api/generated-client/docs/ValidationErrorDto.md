# ValidationErrorDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**row** | **int** |  | 
**column** | **str** |  | 
**value** | **str** |  | 
**message** | **str** |  | 
**type** | [**ValidationErrorType**](ValidationErrorType.md) |  | 

## Example

```python
from publisher_client.models.validation_error_dto import ValidationErrorDto

# TODO update the JSON string below
json = "{}"
# create an instance of ValidationErrorDto from a JSON string
validation_error_dto_instance = ValidationErrorDto.from_json(json)
# print the JSON string representation of the object
print(ValidationErrorDto.to_json())

# convert the object into a dict
validation_error_dto_dict = validation_error_dto_instance.to_dict()
# create an instance of ValidationErrorDto from a dict
validation_error_dto_from_dict = ValidationErrorDto.from_dict(validation_error_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


