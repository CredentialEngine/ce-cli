# FeedbackResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**received** | **bool** |  | [optional] 
**work_item_id** | **int** |  | [optional] 
**work_item_url** | **str** |  | [optional] 

## Example

```python
from consumer_api_client.models.feedback_response_dto import FeedbackResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of FeedbackResponseDto from a JSON string
feedback_response_dto_instance = FeedbackResponseDto.from_json(json)
# print the JSON string representation of the object
print(FeedbackResponseDto.to_json())

# convert the object into a dict
feedback_response_dto_dict = feedback_response_dto_instance.to_dict()
# create an instance of FeedbackResponseDto from a dict
feedback_response_dto_from_dict = FeedbackResponseDto.from_dict(feedback_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


