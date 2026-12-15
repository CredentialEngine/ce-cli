# ManualEntryJurisdictionDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country** | **str** |  | 
**region** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.manual_entry_jurisdiction_dto import ManualEntryJurisdictionDto

# TODO update the JSON string below
json = "{}"
# create an instance of ManualEntryJurisdictionDto from a JSON string
manual_entry_jurisdiction_dto_instance = ManualEntryJurisdictionDto.from_json(json)
# print the JSON string representation of the object
print(ManualEntryJurisdictionDto.to_json())

# convert the object into a dict
manual_entry_jurisdiction_dto_dict = manual_entry_jurisdiction_dto_instance.to_dict()
# create an instance of ManualEntryJurisdictionDto from a dict
manual_entry_jurisdiction_dto_from_dict = ManualEntryJurisdictionDto.from_dict(manual_entry_jurisdiction_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


