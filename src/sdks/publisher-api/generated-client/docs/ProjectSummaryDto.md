# ProjectSummaryDto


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

## Example

```python
from publisher_client.models.project_summary_dto import ProjectSummaryDto

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectSummaryDto from a JSON string
project_summary_dto_instance = ProjectSummaryDto.from_json(json)
# print the JSON string representation of the object
print(ProjectSummaryDto.to_json())

# convert the object into a dict
project_summary_dto_dict = project_summary_dto_instance.to_dict()
# create an instance of ProjectSummaryDto from a dict
project_summary_dto_from_dict = ProjectSummaryDto.from_dict(project_summary_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


