
# Customer

## Structure

`Customer`

## Fields

| Name | Type | Tags | Description |
|  --- | --- | --- | --- |
| `first_name` | `str` | Optional | The first name of the customer |
| `last_name` | `str` | Optional | The last name of the customer |
| `email` | `str` | Optional | The email address of the customer |
| `cc_emails` | `str` | Optional | “A comma-separated list of emails that should be cc’d on all customer communications (e.g., “joe@example.com, sue@example.com”)” |
| `organization` | `str` | Optional | The organization of the customer. If no value, `null` or empty string is provided, `organization` will be populated with the customer's first and last name, separated with a space. |
| `reference` | `str` | Optional | The unique identifier used within your own application for this customer |
| `id` | `int` | Optional | The customer ID in Chargify |
| `created_at` | `datetime` | Optional | The timestamp in which the customer object was created in Chargify |
| `updated_at` | `datetime` | Optional | The timestamp in which the customer object was last edited |
| `address` | `str` | Optional | The customer’s shipping street address (e.g., “123 Main St.”) |
| `address_2` | `str` | Optional | Second line of the customer’s shipping address e.g., “Apt. 100” |
| `city` | `str` | Optional | The customer’s shipping address city (e.g., “Boston”) |
| `state` | `str` | Optional | The customer’s shipping address state (e.g., “MA”) |
| `state_name` | `str` | Optional | The customer's full name of state |
| `zip` | `str` | Optional | The customer’s shipping address zip code (e.g., “12345”) |
| `country` | `str` | Optional | The customer shipping address country |
| `country_name` | `str` | Optional | The customer's full name of country |
| `phone` | `str` | Optional | The phone number of the customer |
| `verified` | `bool` | Optional | Is the customer verified to use ACH as a payment method. |
| `portal_customer_created_at` | `datetime` | Optional | The timestamp of when the Billing Portal entry was created at for the customer |
| `portal_invite_last_sent_at` | `datetime` | Optional | The timestamp of when the Billing Portal invite was last sent at |
| `portal_invite_last_accepted_at` | `datetime` | Optional | The timestamp of when the Billing Portal invite was last accepted |
| `tax_exempt` | `bool` | Optional | The tax exempt status for the customer. Acceptable values are true or 1 for true and false or 0 for false. |
| `surcharging` | `bool` | Optional | Whether surcharging is enabled for the customer. Only included on sites where surcharging control is enabled. |
| `vat_number` | `str` | Optional | The VAT business identification number for the customer. This number is used to determine VAT tax opt out rules. It is not validated when added or updated on a customer record. Instead, it is validated via VIES before calculating taxes. Only valid business identification numbers will allow for VAT opt out. When the customer holds an entity identifier, this field returns that identifier's value, whatever its kind. |
| `vat_country` | `str` | Optional | The two-letter ISO 3166-1 country code that qualifies the customer's VAT number. Set to `null` when an identifier is stored through `entity_identifier_kind` for a kind that is not tied to a VAT country, meaning `company_reg`, `gln`, `duns`, or `lei`. |
| `entity_identifier_kind` | [`EntityIdentifierKind`](../../doc/models/entity-identifier-kind.md) | Optional | The kind of tax or business identifier held by the customer. Returned as `null` when the customer has no entity identifier, including a legacy customer whose `vat_number` predates entity identifiers. |
| `entity_identifier_value` | `str` | Optional | The value of the customer's tax or business identifier. Returned as `null` when the customer has no entity identifier. |
| `parent_id` | `int` | Optional | The parent ID in Chargify if applicable. Parent is another Customer object. |
| `locale` | `str` | Optional | The locale for the customer to identify language-region |
| `default_subscription_group_uid` | `str` | Optional | - |
| `salesforce_id` | `str` | Optional | The Salesforce ID for the customer |
| `tax_exempt_reason` | `str` | Optional | The Tax Exemption Reason Code for the customer |
| `default_auto_renewal_profile_id` | `int` | Optional | The default auto-renewal profile ID for the customer |
| `maxioid` | `str` | Optional | The Maxio-generated unique identifier for the customer. |
| `branding_theme_id` | `int` | Optional | The ID of the Branding Theme assigned to this customer as the customer's default Branding Theme. This customer-level Branding Theme is used when a subscription does not have its own subscription-level Branding Theme.  Available only when Branding Themes are enabled for the site. |
| `electronic_address_kind` | `str` | Optional | The kind of electronic address held by the customer, such as `ovt_fi` or `addressing_line_fr`. Returned as `null` when the customer has no electronic address. |
| `electronic_address_value` | `str` | Optional | The customer's electronic address identifier value. Returned as `null` when the customer has no electronic address. |
| `autopay_enrollment` | `str` | Optional | The customer's autopay enrollment mode: `disabled`, `manual_enroll`, or `auto_enroll`. Returned as `null` when no mode is set. This field is omitted on sites without invoice-centric billing. |

## Example

```python
from advancedbilling.models.customer import Customer

customer = Customer(
    first_name='first_name0',
    last_name='last_name8',
    email='email6',
    cc_emails='cc_emails0',
    organization='organization6'
)
```

