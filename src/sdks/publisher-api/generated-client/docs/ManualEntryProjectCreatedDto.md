# ManualEntryProjectCreatedDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**project_id** | **int** |  | 
**iteration_id** | **int** |  | 

## Example

```python
from publisher_client.models.manual_entry_project_created_dto import ManualEntryProjectCreatedDto

# TODO update the JSON string below
json = "{}"
# create an instance of ManualEntryProjectCreatedDto from a JSON string
manual_entry_project_created_dto_instance = ManualEntryProjectCreatedDto.from_json(json)
# print the JSON string representation of the object
print(ManualEntryProjectCreatedDto.to_json())

# convert the object into a dict
manual_entry_project_created_dto_dict = manual_entry_project_created_dto_instance.to_dict()
# create an instance of ManualEntryProjectCreatedDto from a dict
manual_entry_project_created_dto_from_dict = ManualEntryProjectCreatedDto.from_dict(manual_entry_project_created_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


