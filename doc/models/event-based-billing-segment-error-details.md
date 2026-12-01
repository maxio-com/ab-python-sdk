
# Event Based Billing Segment Error Details

## Structure

`EventBasedBillingSegmentErrorDetails`

## Fields

| Name | Type | Tags | Description |
|  --- | --- | --- | --- |
| `segments` | `Dict[str, Any]` | Optional | The key of the object would be a number (an index in the request array) where the error occurred. In the value object, the key represents the field and the value is an array with error messages. In most cases, this object would contain just one key. |
| `price_point` | `List[str]` | Optional | - |

## Example

```python
import jsonpickle

from advancedbilling.models.event_based_billing_segment_error_details import EventBasedBillingSegmentErrorDetails

event_based_billing_segment_error_details = EventBasedBillingSegmentErrorDetails(
    segments={
        'key0': jsonpickle.decode('{"key1":"val1","key2":"val2"}'),
        'key1': jsonpickle.decode('{"key1":"val1","key2":"val2"}'),
        'key2': jsonpickle.decode('{"key1":"val1","key2":"val2"}')
    },
    price_point=[
        'price_point4',
        'price_point5',
        'price_point6'
    ]
)
```

