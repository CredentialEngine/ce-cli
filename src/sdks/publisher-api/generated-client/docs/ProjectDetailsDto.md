# ProjectDetailsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**project_id** | **int** |  | 
**name** | **str** |  | 
**author_id** | **UUID** |  | 
**status** | [**ProjectStatus**](ProjectStatus.md) |  | 
**publish_status** | [**ProjectPublishStatus**](ProjectPublishStatus.md) |  | 
**project_type** | [**ProjectType**](ProjectType.md) |  | 
**created_at** | **datetime** |  | 
**updated_at** | **datetime** |  | 
**iterations** | [**List[IterationSummaryDto]**](IterationSummaryDto.md) |  | [optional] 
**reviewers** | [**List[ProjectReviewerDto]**](ProjectReviewerDto.md) |  | [optional] 
**publishing_jobs** | [**List[PublishingJobDto]**](PublishingJobDto.md) |  | [optional] 

## Example

```python
from publisher_client.models.project_details_dto import ProjectDetailsDto

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectDetailsDto from a JSON string
project_details_dto_instance = ProjectDetailsDto.from_json(json)
# print the JSON string representation of the object
print(ProjectDetailsDto.to_json())

# convert the object into a dict
project_details_dto_dict = project_details_dto_instance.to_dict()
# create an instance of ProjectDetailsDto from a dict
project_details_dto_from_dict = ProjectDetailsDto.from_dict(project_details_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


