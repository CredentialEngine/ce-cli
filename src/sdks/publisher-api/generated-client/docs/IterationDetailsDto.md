# IterationDetailsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**iteration_id** | **int** |  | 
**author_id** | **UUID** |  | 
**created_at** | **datetime** |  | 
**status** | [**IterationStatus**](IterationStatus.md) |  | 

## Example

```python
from publisher_client.models.iteration_details_dto import IterationDetailsDto

# TODO update the JSON string below
json = "{}"
# create an instance of IterationDetailsDto from a JSON string
iteration_details_dto_instance = IterationDetailsDto.from_json(json)
# print the JSON string representation of the object
print(IterationDetailsDto.to_json())

# convert the object into a dict
iteration_details_dto_dict = iteration_details_dto_instance.to_dict()
# create an instance of IterationDetailsDto from a dict
iteration_details_dto_from_dict = IterationDetailsDto.from_dict(iteration_details_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


