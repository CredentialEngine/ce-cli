# CreateChallengesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ctid** | **str** |  | [optional] 
**verification_method_ids** | **List[str]** |  | [optional] 

## Example

```python
from iir_client.models.create_challenges_request import CreateChallengesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateChallengesRequest from a JSON string
create_challenges_request_instance = CreateChallengesRequest.from_json(json)
# print the JSON string representation of the object
print(CreateChallengesRequest.to_json())

# convert the object into a dict
create_challenges_request_dict = create_challenges_request_instance.to_dict()
# create an instance of CreateChallengesRequest from a dict
create_challenges_request_from_dict = CreateChallengesRequest.from_dict(create_challenges_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


