# JsonLdItemDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**ctid** | **str** |  | [optional] 
**json_ld** | **object** |  | [optional] 

## Example

```python
from publisher_client.models.json_ld_item_dto import JsonLdItemDto

# TODO update the JSON string below
json = "{}"
# create an instance of JsonLdItemDto from a JSON string
json_ld_item_dto_instance = JsonLdItemDto.from_json(json)
# print the JSON string representation of the object
print(JsonLdItemDto.to_json())

# convert the object into a dict
json_ld_item_dto_dict = json_ld_item_dto_instance.to_dict()
# create an instance of JsonLdItemDto from a dict
json_ld_item_dto_from_dict = JsonLdItemDto.from_dict(json_ld_item_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


