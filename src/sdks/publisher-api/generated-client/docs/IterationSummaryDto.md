# IterationSummaryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**iteration_id** | **int** |  | 
**author_id** | **UUID** |  | 
**created_at** | **datetime** |  | 
**status** | [**IterationStatus**](IterationStatus.md) |  | 

## Example

```python
from publisher_client.models.iteration_summary_dto import IterationSummaryDto

# TODO update the JSON string below
json = "{}"
# create an instance of IterationSummaryDto from a JSON string
iteration_summary_dto_instance = IterationSummaryDto.from_json(json)
# print the JSON string representation of the object
print(IterationSummaryDto.to_json())

# convert the object into a dict
iteration_summary_dto_dict = iteration_summary_dto_instance.to_dict()
# create an instance of IterationSummaryDto from a dict
iteration_summary_dto_from_dict = IterationSummaryDto.from_dict(iteration_summary_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


