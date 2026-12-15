# SaveChallengeTokenRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ctid** | **str** |  | [optional] 
**challenge_id** | **UUID** |  | [optional] 
**token** | **str** |  | [optional] 

## Example

```python
from iir_client.models.save_challenge_token_request import SaveChallengeTokenRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SaveChallengeTokenRequest from a JSON string
save_challenge_token_request_instance = SaveChallengeTokenRequest.from_json(json)
# print the JSON string representation of the object
print(SaveChallengeTokenRequest.to_json())

# convert the object into a dict
save_challenge_token_request_dict = save_challenge_token_request_instance.to_dict()
# create an instance of SaveChallengeTokenRequest from a dict
save_challenge_token_request_from_dict = SaveChallengeTokenRequest.from_dict(save_challenge_token_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


