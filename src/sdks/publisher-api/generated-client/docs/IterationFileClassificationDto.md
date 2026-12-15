# IterationFileClassificationDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_name** | **str** |  | 
**resource_class** | **str** |  | 

## Example

```python
from publisher_client.models.iteration_file_classification_dto import IterationFileClassificationDto

# TODO update the JSON string below
json = "{}"
# create an instance of IterationFileClassificationDto from a JSON string
iteration_file_classification_dto_instance = IterationFileClassificationDto.from_json(json)
# print the JSON string representation of the object
print(IterationFileClassificationDto.to_json())

# convert the object into a dict
iteration_file_classification_dto_dict = iteration_file_classification_dto_instance.to_dict()
# create an instance of IterationFileClassificationDto from a dict
iteration_file_classification_dto_from_dict = IterationFileClassificationDto.from_dict(iteration_file_classification_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


