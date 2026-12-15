# ReviewersAddedMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**user_ids** | **List[UUID]** |  | [optional] 

## Example

```python
from publisher_client.models.reviewers_added_metadata import ReviewersAddedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of ReviewersAddedMetadata from a JSON string
reviewers_added_metadata_instance = ReviewersAddedMetadata.from_json(json)
# print the JSON string representation of the object
print(ReviewersAddedMetadata.to_json())

# convert the object into a dict
reviewers_added_metadata_dict = reviewers_added_metadata_instance.to_dict()
# create an instance of ReviewersAddedMetadata from a dict
reviewers_added_metadata_from_dict = ReviewersAddedMetadata.from_dict(reviewers_added_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


