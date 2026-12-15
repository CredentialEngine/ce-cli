# ManualEntryIdentifierDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type_name** | **str** |  | 
**value_code** | **str** |  | 
**type_uri** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.manual_entry_identifier_dto import ManualEntryIdentifierDto

# TODO update the JSON string below
json = "{}"
# create an instance of ManualEntryIdentifierDto from a JSON string
manual_entry_identifier_dto_instance = ManualEntryIdentifierDto.from_json(json)
# print the JSON string representation of the object
print(ManualEntryIdentifierDto.to_json())

# convert the object into a dict
manual_entry_identifier_dto_dict = manual_entry_identifier_dto_instance.to_dict()
# create an instance of ManualEntryIdentifierDto from a dict
manual_entry_identifier_dto_from_dict = ManualEntryIdentifierDto.from_dict(manual_entry_identifier_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


