# SchemaTermDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**term** | **str** |  | 
**label** | **str** |  | 
**description** | **str** |  | [optional] 

## Example

```python
from consumer_api_client.models.schema_term_details import SchemaTermDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SchemaTermDetails from a JSON string
schema_term_details_instance = SchemaTermDetails.from_json(json)
# print the JSON string representation of the object
print(SchemaTermDetails.to_json())

# convert the object into a dict
schema_term_details_dict = schema_term_details_instance.to_dict()
# create an instance of SchemaTermDetails from a dict
schema_term_details_from_dict = SchemaTermDetails.from_dict(schema_term_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


