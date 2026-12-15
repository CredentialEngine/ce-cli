# ManualEntryDurationDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exact_value** | **float** |  | [optional] 
**minimum_value** | **float** |  | [optional] 
**maximum_value** | **float** |  | [optional] 
**unit** | **str** |  | [optional] 
**description** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.manual_entry_duration_dto import ManualEntryDurationDto

# TODO update the JSON string below
json = "{}"
# create an instance of ManualEntryDurationDto from a JSON string
manual_entry_duration_dto_instance = ManualEntryDurationDto.from_json(json)
# print the JSON string representation of the object
print(ManualEntryDurationDto.to_json())

# convert the object into a dict
manual_entry_duration_dto_dict = manual_entry_duration_dto_instance.to_dict()
# create an instance of ManualEntryDurationDto from a dict
manual_entry_duration_dto_from_dict = ManualEntryDurationDto.from_dict(manual_entry_duration_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


