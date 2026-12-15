# ProjectReviewerDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **UUID** |  | 
**is_required** | **bool** |  | [optional] 
**is_approved** | **bool** |  | [optional] 

## Example

```python
from publisher_client.models.project_reviewer_dto import ProjectReviewerDto

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectReviewerDto from a JSON string
project_reviewer_dto_instance = ProjectReviewerDto.from_json(json)
# print the JSON string representation of the object
print(ProjectReviewerDto.to_json())

# convert the object into a dict
project_reviewer_dto_dict = project_reviewer_dto_instance.to_dict()
# create an instance of ProjectReviewerDto from a dict
project_reviewer_dto_from_dict = ProjectReviewerDto.from_dict(project_reviewer_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


