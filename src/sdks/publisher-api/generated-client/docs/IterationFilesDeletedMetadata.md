# IterationFilesDeletedMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**iteration_id** | **int** |  | [optional] 
**count** | **int** |  | [optional] 
**file_names** | **List[str]** |  | [optional] 

## Example

```python
from publisher_client.models.iteration_files_deleted_metadata import IterationFilesDeletedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of IterationFilesDeletedMetadata from a JSON string
iteration_files_deleted_metadata_instance = IterationFilesDeletedMetadata.from_json(json)
# print the JSON string representation of the object
print(IterationFilesDeletedMetadata.to_json())

# convert the object into a dict
iteration_files_deleted_metadata_dict = iteration_files_deleted_metadata_instance.to_dict()
# create an instance of IterationFilesDeletedMetadata from a dict
iteration_files_deleted_metadata_from_dict = IterationFilesDeletedMetadata.from_dict(iteration_files_deleted_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


