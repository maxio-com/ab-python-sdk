
# Event Based Billing Segment Exception

## Structure

`EventBasedBillingSegmentException`

## Fields

| Name | Type | Tags | Description |
|  --- | --- | --- | --- |
| `errors` | [`EventBasedBillingSegmentErrorDetails`](../../doc/models/event-based-billing-segment-error-details.md) | Required | - |

## Example

```python
try:
    # make the API call
except EventBasedBillingSegmentException as e:
    print(e)
except APIException as e:
    print(e)
```

