# ReviewersRemovedMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**user_ids** | **List[UUID]** |  | [optional] 

## Example

```python
from publisher_client.models.reviewers_removed_metadata import ReviewersRemovedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of ReviewersRemovedMetadata from a JSON string
reviewers_removed_metadata_instance = ReviewersRemovedMetadata.from_json(json)
# print the JSON string representation of the object
print(ReviewersRemovedMetadata.to_json())

# convert the object into a dict
reviewers_removed_metadata_dict = reviewers_removed_metadata_instance.to_dict()
# create an instance of ReviewersRemovedMetadata from a dict
reviewers_removed_metadata_from_dict = ReviewersRemovedMetadata.from_dict(reviewers_removed_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


