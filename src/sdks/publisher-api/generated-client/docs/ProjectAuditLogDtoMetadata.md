# ProjectAuditLogDtoMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**iteration_id** | **int** |  | [optional] 
**count** | **int** |  | [optional] 
**file_names** | **List[str]** |  | [optional] 
**user_ids** | **List[UUID]** |  | [optional] 

## Example

```python
from publisher_client.models.project_audit_log_dto_metadata import ProjectAuditLogDtoMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectAuditLogDtoMetadata from a JSON string
project_audit_log_dto_metadata_instance = ProjectAuditLogDtoMetadata.from_json(json)
# print the JSON string representation of the object
print(ProjectAuditLogDtoMetadata.to_json())

# convert the object into a dict
project_audit_log_dto_metadata_dict = project_audit_log_dto_metadata_instance.to_dict()
# create an instance of ProjectAuditLogDtoMetadata from a dict
project_audit_log_dto_metadata_from_dict = ProjectAuditLogDtoMetadata.from_dict(project_audit_log_dto_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


