# ProjectAuditLogDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**project_id** | **int** |  | 
**iteration_id** | **int** |  | [optional] 
**actor_user_id** | **UUID** |  | 
**created_at** | **datetime** |  | 
**event_type** | [**AuditEventTypes**](AuditEventTypes.md) |  | 
**description** | **str** |  | 
**metadata** | [**ProjectAuditLogDtoMetadata**](ProjectAuditLogDtoMetadata.md) |  | [optional] 

## Example

```python
from publisher_client.models.project_audit_log_dto import ProjectAuditLogDto

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectAuditLogDto from a JSON string
project_audit_log_dto_instance = ProjectAuditLogDto.from_json(json)
# print the JSON string representation of the object
print(ProjectAuditLogDto.to_json())

# convert the object into a dict
project_audit_log_dto_dict = project_audit_log_dto_instance.to_dict()
# create an instance of ProjectAuditLogDto from a dict
project_audit_log_dto_from_dict = ProjectAuditLogDto.from_dict(project_audit_log_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


