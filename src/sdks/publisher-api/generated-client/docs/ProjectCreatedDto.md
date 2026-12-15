# ProjectCreatedDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**project_id** | **int** |  | 

## Example

```python
from publisher_client.models.project_created_dto import ProjectCreatedDto

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectCreatedDto from a JSON string
project_created_dto_instance = ProjectCreatedDto.from_json(json)
# print the JSON string representation of the object
print(ProjectCreatedDto.to_json())

# convert the object into a dict
project_created_dto_dict = project_created_dto_instance.to_dict()
# create an instance of ProjectCreatedDto from a dict
project_created_dto_from_dict = ProjectCreatedDto.from_dict(project_created_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


