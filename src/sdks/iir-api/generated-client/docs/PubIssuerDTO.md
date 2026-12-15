# PubIssuerDTO


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ctid** | **str** |  | [optional] 
**did** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**legal_name** | **str** |  | [optional] 
**credential_registry_uri** | **str** |  | [optional] 
**subject_web_page** | **str** |  | [optional] 
**logo_base64** | **str** |  | [optional] 
**logo_uri** | **str** |  | [optional] 
**valid_from** | **datetime** |  | [optional] 
**valid_until** | **datetime** |  | [optional] 

## Example

```python
from iir_client.models.pub_issuer_dto import PubIssuerDTO

# TODO update the JSON string below
json = "{}"
# create an instance of PubIssuerDTO from a JSON string
pub_issuer_dto_instance = PubIssuerDTO.from_json(json)
# print the JSON string representation of the object
print(PubIssuerDTO.to_json())

# convert the object into a dict
pub_issuer_dto_dict = pub_issuer_dto_instance.to_dict()
# create an instance of PubIssuerDTO from a dict
pub_issuer_dto_from_dict = PubIssuerDTO.from_dict(pub_issuer_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


