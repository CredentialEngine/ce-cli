# TemplatePropertyDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**var_property** | **str** |  | [optional] 
**definition** | **str** |  | [optional] 
**specification** | **str** |  | [optional] 
**link** | **str** |  | [optional] 
**controlled_vocabulary** | **str** |  | [optional] 
**allowed_values** | **List[str]** |  | [optional] 
**multiple** | **bool** |  | [optional] 
**required** | **bool** |  | [optional] 
**sample** | **str** |  | [optional] 
**order** | **int** |  | [optional] 

## Example

```python
from publisher_client.models.template_property_dto import TemplatePropertyDto

# TODO update the JSON string below
json = "{}"
# create an instance of TemplatePropertyDto from a JSON string
template_property_dto_instance = TemplatePropertyDto.from_json(json)
# print the JSON string representation of the object
print(TemplatePropertyDto.to_json())

# convert the object into a dict
template_property_dto_dict = template_property_dto_instance.to_dict()
# create an instance of TemplatePropertyDto from a dict
template_property_dto_from_dict = TemplatePropertyDto.from_dict(template_property_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


