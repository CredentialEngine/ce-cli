# JobResultDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_type** | **str** |  | 
**success** | **bool** |  | [optional] 
**error_message** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.job_result_dto import JobResultDto

# TODO update the JSON string below
json = "{}"
# create an instance of JobResultDto from a JSON string
job_result_dto_instance = JobResultDto.from_json(json)
# print the JSON string representation of the object
print(JobResultDto.to_json())

# convert the object into a dict
job_result_dto_dict = job_result_dto_instance.to_dict()
# create an instance of JobResultDto from a dict
job_result_dto_from_dict = JobResultDto.from_dict(job_result_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


