# ChangesetUploadResultDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**community** | **str** |  | 
**tenant** | **str** |  | 
**source_key** | **str** |  | 
**container_name** | **str** |  | 
**blob_path** | **str** |  | 
**file_name** | **str** |  | 
**size_bytes** | **int** |  | [optional] 
**archive_file_count** | **int** |  | [optional] 
**archive_uncompressed_bytes** | **int** |  | [optional] 
**changeset_uri** | **str** |  | 
**target_data_uri** | **str** |  | 
**archive_target_uri** | **str** |  | 
**workflow_name** | **str** |  | 
**received_at_utc** | **datetime** |  | [optional] 

## Example

```python
from publisher_client.models.changeset_upload_result_dto import ChangesetUploadResultDto

# TODO update the JSON string below
json = "{}"
# create an instance of ChangesetUploadResultDto from a JSON string
changeset_upload_result_dto_instance = ChangesetUploadResultDto.from_json(json)
# print the JSON string representation of the object
print(ChangesetUploadResultDto.to_json())

# convert the object into a dict
changeset_upload_result_dto_dict = changeset_upload_result_dto_instance.to_dict()
# create an instance of ChangesetUploadResultDto from a dict
changeset_upload_result_dto_from_dict = ChangesetUploadResultDto.from_dict(changeset_upload_result_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


