# TemplateSectionDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**order** | **int** |  | [optional] 
**properties** | [**List[TemplatePropertyDto]**](TemplatePropertyDto.md) |  | [optional] 

## Example

```python
from publisher_client.models.template_section_dto import TemplateSectionDto

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateSectionDto from a JSON string
template_section_dto_instance = TemplateSectionDto.from_json(json)
# print the JSON string representation of the object
print(TemplateSectionDto.to_json())

# convert the object into a dict
template_section_dto_dict = template_section_dto_instance.to_dict()
# create an instance of TemplateSectionDto from a dict
template_section_dto_from_dict = TemplateSectionDto.from_dict(template_section_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


