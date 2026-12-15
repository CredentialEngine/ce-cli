# PublishingJobDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_id** | **UUID** |  | 
**iteration_id** | **int** |  | 
**stage** | [**PublishingStage**](PublishingStage.md) |  | 
**status** | **str** |  | 
**workflow_name** | **str** |  | [optional] 
**error_message** | **str** |  | [optional] 
**updated_at** | **datetime** |  | 

## Example

```python
from publisher_client.models.publishing_job_dto import PublishingJobDto

# TODO update the JSON string below
json = "{}"
# create an instance of PublishingJobDto from a JSON string
publishing_job_dto_instance = PublishingJobDto.from_json(json)
# print the JSON string representation of the object
print(PublishingJobDto.to_json())

# convert the object into a dict
publishing_job_dto_dict = publishing_job_dto_instance.to_dict()
# create an instance of PublishingJobDto from a dict
publishing_job_dto_from_dict = PublishingJobDto.from_dict(publishing_job_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


