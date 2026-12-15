# IterationDeleteDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delete_file_names** | **List[str]** |  | 

## Example

```python
from publisher_client.models.iteration_delete_dto import IterationDeleteDto

# TODO update the JSON string below
json = "{}"
# create an instance of IterationDeleteDto from a JSON string
iteration_delete_dto_instance = IterationDeleteDto.from_json(json)
# print the JSON string representation of the object
print(IterationDeleteDto.to_json())

# convert the object into a dict
iteration_delete_dto_dict = iteration_delete_dto_instance.to_dict()
# create an instance of IterationDeleteDto from a dict
iteration_delete_dto_from_dict = IterationDeleteDto.from_dict(iteration_delete_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


