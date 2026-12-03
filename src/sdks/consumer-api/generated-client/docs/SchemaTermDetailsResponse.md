# SchemaTermDetailsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**terms** | [**List[SchemaTermDetails]**](SchemaTermDetails.md) |  | 

## Example

```python
from consumer_api_client.models.schema_term_details_response import SchemaTermDetailsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SchemaTermDetailsResponse from a JSON string
schema_term_details_response_instance = SchemaTermDetailsResponse.from_json(json)
# print the JSON string representation of the object
print(SchemaTermDetailsResponse.to_json())

# convert the object into a dict
schema_term_details_response_dict = schema_term_details_response_instance.to_dict()
# create an instance of SchemaTermDetailsResponse from a dict
schema_term_details_response_from_dict = SchemaTermDetailsResponse.from_dict(schema_term_details_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


