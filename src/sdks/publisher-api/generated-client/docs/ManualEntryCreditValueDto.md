# ManualEntryCreditValueDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credit_unit_type** | **str** |  | [optional] 
**exact_value** | **float** |  | [optional] 
**minimum_value** | **float** |  | [optional] 
**maximum_value** | **float** |  | [optional] 
**description** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.manual_entry_credit_value_dto import ManualEntryCreditValueDto

# TODO update the JSON string below
json = "{}"
# create an instance of ManualEntryCreditValueDto from a JSON string
manual_entry_credit_value_dto_instance = ManualEntryCreditValueDto.from_json(json)
# print the JSON string representation of the object
print(ManualEntryCreditValueDto.to_json())

# convert the object into a dict
manual_entry_credit_value_dto_dict = manual_entry_credit_value_dto_instance.to_dict()
# create an instance of ManualEntryCreditValueDto from a dict
manual_entry_credit_value_dto_from_dict = ManualEntryCreditValueDto.from_dict(manual_entry_credit_value_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


