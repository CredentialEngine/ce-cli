# AddProjectReviewerDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **UUID** |  | 
**is_required** | **bool** |  | [optional] 

## Example

```python
from publisher_client.models.add_project_reviewer_dto import AddProjectReviewerDto

# TODO update the JSON string below
json = "{}"
# create an instance of AddProjectReviewerDto from a JSON string
add_project_reviewer_dto_instance = AddProjectReviewerDto.from_json(json)
# print the JSON string representation of the object
print(AddProjectReviewerDto.to_json())

# convert the object into a dict
add_project_reviewer_dto_dict = add_project_reviewer_dto_instance.to_dict()
# create an instance of AddProjectReviewerDto from a dict
add_project_reviewer_dto_from_dict = AddProjectReviewerDto.from_dict(add_project_reviewer_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


