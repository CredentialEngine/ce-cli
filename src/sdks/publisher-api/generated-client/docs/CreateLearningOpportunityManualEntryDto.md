# CreateLearningOpportunityManualEntryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**primary_organization** | **str** |  | 
**offered_by_primary_organization** | **bool** |  | [optional] 
**external_identifier** | **str** |  | [optional] 
**learning_type** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**subject_webpage** | **str** |  | 
**life_cycle_status_type** | **str** |  | 
**language** | **str** |  | 
**available_online_at** | **str** |  | [optional] 
**availability_listing** | **str** |  | [optional] 
**in_catalog** | **str** |  | [optional] 
**is_non_credit** | **bool** |  | [optional] 
**is_registered_apprenticeship** | **bool** |  | [optional] 
**coded_notation** | **str** |  | [optional] 
**identifiers** | [**List[ManualEntryIdentifierDto]**](ManualEntryIdentifierDto.md) |  | [optional] 
**version_identifiers** | [**List[ManualEntryIdentifierDto]**](ManualEntryIdentifierDto.md) |  | [optional] 
**alternate_names** | **List[str]** |  | [optional] 
**subjects** | **List[str]** |  | [optional] 
**keywords** | **List[str]** |  | [optional] 
**audience_level_types** | **List[str]** |  | [optional] 
**audience_types** | **List[str]** |  | [optional] 
**delivery_types** | **List[str]** |  | [optional] 
**delivery_type_description** | **str** |  | [optional] 
**learning_method_types** | **List[str]** |  | [optional] 
**learning_method_description** | **str** |  | [optional] 
**estimated_duration** | [**ManualEntryDurationDto**](ManualEntryDurationDto.md) |  | [optional] 
**jurisdictions** | [**List[ManualEntryJurisdictionDto]**](ManualEntryJurisdictionDto.md) |  | [optional] 
**credit_value** | [**ManualEntryCreditValueDto**](ManualEntryCreditValueDto.md) |  | [optional] 
**date_effective** | **str** |  | [optional] 
**expiration_date** | **str** |  | [optional] 

## Example

```python
from publisher_client.models.create_learning_opportunity_manual_entry_dto import CreateLearningOpportunityManualEntryDto

# TODO update the JSON string below
json = "{}"
# create an instance of CreateLearningOpportunityManualEntryDto from a JSON string
create_learning_opportunity_manual_entry_dto_instance = CreateLearningOpportunityManualEntryDto.from_json(json)
# print the JSON string representation of the object
print(CreateLearningOpportunityManualEntryDto.to_json())

# convert the object into a dict
create_learning_opportunity_manual_entry_dto_dict = create_learning_opportunity_manual_entry_dto_instance.to_dict()
# create an instance of CreateLearningOpportunityManualEntryDto from a dict
create_learning_opportunity_manual_entry_dto_from_dict = CreateLearningOpportunityManualEntryDto.from_dict(create_learning_opportunity_manual_entry_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


