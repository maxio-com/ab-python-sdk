"""advanced_billing.

This file was automatically generated for Maxio by APIMATIC v3.0 (
 https://www.apimatic.io ).
"""

# ruff: noqa: E501
from advancedbilling.api_helper import APIHelper
from advancedbilling.models.allocation_settings import (
    AllocationSettings,
)
from advancedbilling.models.net_terms import (
    NetTerms,
)
from advancedbilling.models.organization_address import (
    OrganizationAddress,
)
from advancedbilling.models.tax_configuration import (
    TaxConfiguration,
)


class Site(object):
    """Implementation of the 'Site' model.

    Attributes:
        id (int): The model property of type int.
        name (str): The model property of type str.
        subdomain (str): The model property of type str.
        currency (str): The model property of type str.
        seller_id (int): The model property of type int.
        non_primary_currencies (List[str]): The model property of type List[str].
        relationship_invoicing_enabled (bool): The model property of type bool.
        schedule_subscription_cancellation_enabled (bool): The model property of type
            bool.
        customer_hierarchy_enabled (bool): The model property of type bool.
        whopays_enabled (bool): The model property of type bool.
        whopays_default_payer (str): The model property of type str.
        allocation_settings (AllocationSettings): The model property of type
            AllocationSettings.
        default_payment_collection_method (str): The model property of type str.
        organization_address (OrganizationAddress): The model property of type
            OrganizationAddress.
        tax_configuration (TaxConfiguration): The model property of type
            TaxConfiguration.
        net_terms (NetTerms): The model property of type NetTerms.
        multi_frequency_enabled (bool): Whether the site has the multi-frequency
            billing feature enabled. Only present when relationship invoicing is
            active.
        auto_renewals_enabled (bool): Whether the auto-renewals feature is enabled
            for this site.
        list_pricing_enabled (bool): Indicates whether the site has list vs sales
            pricing enabled.
        planless_subscriptions_enabled (bool): Indicates whether the site allows
            subscriptions without a plan.
        portal_enabled (bool): Whether the Billing Portal is enabled for this site.
        test (bool): The model property of type bool.
        entitlements_enabled (bool): Whether Entitlements is enabled for this site.
        wallets_enabled (bool): Whether Wallets is enabled for this site.
        accepted_payment_types (List[str]): Payment types accepted by this site, such
            as `credit_card` or `bank_account`. The array is empty if no supported
            payment type is available.
        additional_properties (Dict[str, object]): The additional properties for the
            model.

    """

    # Create a mapping from Model property names to API property names
    _names = {
        "id": "id",
        "name": "name",
        "subdomain": "subdomain",
        "currency": "currency",
        "seller_id": "seller_id",
        "non_primary_currencies": "non_primary_currencies",
        "relationship_invoicing_enabled": "relationship_invoicing_enabled",
        "schedule_subscription_cancellation_enabled":
            "schedule_subscription_cancellation_enabled",
        "customer_hierarchy_enabled": "customer_hierarchy_enabled",
        "whopays_enabled": "whopays_enabled",
        "whopays_default_payer": "whopays_default_payer",
        "allocation_settings": "allocation_settings",
        "default_payment_collection_method": "default_payment_collection_method",
        "organization_address": "organization_address",
        "tax_configuration": "tax_configuration",
        "net_terms": "net_terms",
        "multi_frequency_enabled": "multi_frequency_enabled",
        "auto_renewals_enabled": "auto_renewals_enabled",
        "list_pricing_enabled": "list_pricing_enabled",
        "planless_subscriptions_enabled": "planless_subscriptions_enabled",
        "portal_enabled": "portal_enabled",
        "test": "test",
        "entitlements_enabled": "entitlements_enabled",
        "wallets_enabled": "wallets_enabled",
        "accepted_payment_types": "accepted_payment_types",
    }

    _optionals = [
        "id",
        "name",
        "subdomain",
        "currency",
        "seller_id",
        "non_primary_currencies",
        "relationship_invoicing_enabled",
        "schedule_subscription_cancellation_enabled",
        "customer_hierarchy_enabled",
        "whopays_enabled",
        "whopays_default_payer",
        "allocation_settings",
        "default_payment_collection_method",
        "organization_address",
        "tax_configuration",
        "net_terms",
        "multi_frequency_enabled",
        "auto_renewals_enabled",
        "list_pricing_enabled",
        "planless_subscriptions_enabled",
        "portal_enabled",
        "test",
        "entitlements_enabled",
        "wallets_enabled",
        "accepted_payment_types",
    ]

    def __init__(
        self,
        id=APIHelper.SKIP,
        name=APIHelper.SKIP,
        subdomain=APIHelper.SKIP,
        currency=APIHelper.SKIP,
        seller_id=APIHelper.SKIP,
        non_primary_currencies=APIHelper.SKIP,
        relationship_invoicing_enabled=APIHelper.SKIP,
        schedule_subscription_cancellation_enabled=APIHelper.SKIP,
        customer_hierarchy_enabled=APIHelper.SKIP,
        whopays_enabled=APIHelper.SKIP,
        whopays_default_payer=APIHelper.SKIP,
        allocation_settings=APIHelper.SKIP,
        default_payment_collection_method=APIHelper.SKIP,
        organization_address=APIHelper.SKIP,
        tax_configuration=APIHelper.SKIP,
        net_terms=APIHelper.SKIP,
        multi_frequency_enabled=APIHelper.SKIP,
        auto_renewals_enabled=APIHelper.SKIP,
        list_pricing_enabled=APIHelper.SKIP,
        planless_subscriptions_enabled=APIHelper.SKIP,
        portal_enabled=APIHelper.SKIP,
        test=APIHelper.SKIP,
        entitlements_enabled=APIHelper.SKIP,
        wallets_enabled=APIHelper.SKIP,
        accepted_payment_types=APIHelper.SKIP,
        additional_properties=None):
        """Initialize a Site instance."""
        # Initialize members of the class
        if id is not APIHelper.SKIP:
            self.id = id
        if name is not APIHelper.SKIP:
            self.name = name
        if subdomain is not APIHelper.SKIP:
            self.subdomain = subdomain
        if currency is not APIHelper.SKIP:
            self.currency = currency
        if seller_id is not APIHelper.SKIP:
            self.seller_id = seller_id
        if non_primary_currencies is not APIHelper.SKIP:
            self.non_primary_currencies = non_primary_currencies
        if relationship_invoicing_enabled is not APIHelper.SKIP:
            self.relationship_invoicing_enabled = relationship_invoicing_enabled
        if schedule_subscription_cancellation_enabled is not APIHelper.SKIP:
            self.schedule_subscription_cancellation_enabled =\
                 schedule_subscription_cancellation_enabled
        if customer_hierarchy_enabled is not APIHelper.SKIP:
            self.customer_hierarchy_enabled = customer_hierarchy_enabled
        if whopays_enabled is not APIHelper.SKIP:
            self.whopays_enabled = whopays_enabled
        if whopays_default_payer is not APIHelper.SKIP:
            self.whopays_default_payer = whopays_default_payer
        if allocation_settings is not APIHelper.SKIP:
            self.allocation_settings = allocation_settings
        if default_payment_collection_method is not APIHelper.SKIP:
            self.default_payment_collection_method =\
                 default_payment_collection_method
        if organization_address is not APIHelper.SKIP:
            self.organization_address = organization_address
        if tax_configuration is not APIHelper.SKIP:
            self.tax_configuration = tax_configuration
        if net_terms is not APIHelper.SKIP:
            self.net_terms = net_terms
        if multi_frequency_enabled is not APIHelper.SKIP:
            self.multi_frequency_enabled = multi_frequency_enabled
        if auto_renewals_enabled is not APIHelper.SKIP:
            self.auto_renewals_enabled = auto_renewals_enabled
        if list_pricing_enabled is not APIHelper.SKIP:
            self.list_pricing_enabled = list_pricing_enabled
        if planless_subscriptions_enabled is not APIHelper.SKIP:
            self.planless_subscriptions_enabled = planless_subscriptions_enabled
        if portal_enabled is not APIHelper.SKIP:
            self.portal_enabled = portal_enabled
        if test is not APIHelper.SKIP:
            self.test = test
        if entitlements_enabled is not APIHelper.SKIP:
            self.entitlements_enabled = entitlements_enabled
        if wallets_enabled is not APIHelper.SKIP:
            self.wallets_enabled = wallets_enabled
        if accepted_payment_types is not APIHelper.SKIP:
            self.accepted_payment_types = accepted_payment_types

        # Add additional model properties to the instance
        if additional_properties is None:
            additional_properties = {}
        self.additional_properties = additional_properties

    @classmethod
    def from_dictionary(cls,
                        dictionary):
        """Create an instance of this model from a dictionary

        Args:
            dictionary (dictionary): A dictionary representation of the object
            as obtained from the deserialization of the server's response. The
            keys MUST match property names in the API description.

        Returns:
            object: An instance of this structure class.

        """
        if not isinstance(dictionary, dict) or dictionary is None:
            return None

        # Extract variables from the dictionary
        id =\
            dictionary.get("id")\
            if dictionary.get("id")\
                else APIHelper.SKIP
        name =\
            dictionary.get("name")\
            if dictionary.get("name")\
                else APIHelper.SKIP
        subdomain =\
            dictionary.get("subdomain")\
            if dictionary.get("subdomain")\
                else APIHelper.SKIP
        currency =\
            dictionary.get("currency")\
            if dictionary.get("currency")\
                else APIHelper.SKIP
        seller_id =\
            dictionary.get("seller_id")\
            if dictionary.get("seller_id")\
                else APIHelper.SKIP
        non_primary_currencies =\
            dictionary.get("non_primary_currencies")\
            if dictionary.get("non_primary_currencies")\
                else APIHelper.SKIP
        relationship_invoicing_enabled =\
            dictionary.get("relationship_invoicing_enabled")\
            if "relationship_invoicing_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        schedule_subscription_cancellation_enabled =\
            dictionary.get("schedule_subscription_cancellation_enabled")\
            if "schedule_subscription_cancellation_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        customer_hierarchy_enabled =\
            dictionary.get("customer_hierarchy_enabled")\
            if "customer_hierarchy_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        whopays_enabled =\
            dictionary.get("whopays_enabled")\
            if "whopays_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        whopays_default_payer =\
            dictionary.get("whopays_default_payer")\
            if dictionary.get("whopays_default_payer")\
                else APIHelper.SKIP
        allocation_settings =\
            AllocationSettings.from_dictionary(
                dictionary.get("allocation_settings"))\
                if "allocation_settings" in dictionary.keys()\
                else APIHelper.SKIP
        default_payment_collection_method =\
            dictionary.get("default_payment_collection_method")\
            if dictionary.get("default_payment_collection_method")\
                else APIHelper.SKIP
        organization_address =\
            OrganizationAddress.from_dictionary(
                dictionary.get("organization_address"))\
                if "organization_address" in dictionary.keys()\
                else APIHelper.SKIP
        tax_configuration =\
            TaxConfiguration.from_dictionary(
                dictionary.get("tax_configuration"))\
                if "tax_configuration" in dictionary.keys()\
                else APIHelper.SKIP
        net_terms =\
            NetTerms.from_dictionary(
                dictionary.get("net_terms"))\
                if "net_terms" in dictionary.keys()\
                else APIHelper.SKIP
        multi_frequency_enabled =\
            dictionary.get("multi_frequency_enabled")\
            if "multi_frequency_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        auto_renewals_enabled =\
            dictionary.get("auto_renewals_enabled")\
            if "auto_renewals_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        list_pricing_enabled =\
            dictionary.get("list_pricing_enabled")\
            if "list_pricing_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        planless_subscriptions_enabled =\
            dictionary.get("planless_subscriptions_enabled")\
            if "planless_subscriptions_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        portal_enabled =\
            dictionary.get("portal_enabled")\
            if "portal_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        test =\
            dictionary.get("test")\
            if "test" in dictionary.keys()\
                else APIHelper.SKIP
        entitlements_enabled =\
            dictionary.get("entitlements_enabled")\
            if "entitlements_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        wallets_enabled =\
            dictionary.get("wallets_enabled")\
            if "wallets_enabled" in dictionary.keys()\
                else APIHelper.SKIP
        accepted_payment_types =\
            dictionary.get("accepted_payment_types")\
            if dictionary.get("accepted_payment_types")\
                else APIHelper.SKIP

        # Clean out expected properties from dictionary
        additional_properties =\
            {k: v for k, v in dictionary.items() if k not in cls._names.values()}

        # Return an object of this model
        return cls(id,
                   name,
                   subdomain,
                   currency,
                   seller_id,
                   non_primary_currencies,
                   relationship_invoicing_enabled,
                   schedule_subscription_cancellation_enabled,
                   customer_hierarchy_enabled,
                   whopays_enabled,
                   whopays_default_payer,
                   allocation_settings,
                   default_payment_collection_method,
                   organization_address,
                   tax_configuration,
                   net_terms,
                   multi_frequency_enabled,
                   auto_renewals_enabled,
                   list_pricing_enabled,
                   planless_subscriptions_enabled,
                   portal_enabled,
                   test,
                   entitlements_enabled,
                   wallets_enabled,
                   accepted_payment_types,
                   additional_properties)

    def __repr__(self):
        """Return a unambiguous string representation."""
        _id=(
            self.id
            if hasattr(self, "id")
            else None
        )
        _name=(
            self.name
            if hasattr(self, "name")
            else None
        )
        _subdomain=(
            self.subdomain
            if hasattr(self, "subdomain")
            else None
        )
        _currency=(
            self.currency
            if hasattr(self, "currency")
            else None
        )
        _seller_id=(
            self.seller_id
            if hasattr(self, "seller_id")
            else None
        )
        _non_primary_currencies=(
            self.non_primary_currencies
            if hasattr(self, "non_primary_currencies")
            else None
        )
        _relationship_invoicing_enabled=(
            self.relationship_invoicing_enabled
            if hasattr(self, "relationship_invoicing_enabled")
            else None
        )
        _schedule_subscription_cancellation_enabled=(
            self.schedule_subscription_cancellation_enabled
            if hasattr(self, "schedule_subscription_cancellation_enabled")
            else None
        )
        _customer_hierarchy_enabled=(
            self.customer_hierarchy_enabled
            if hasattr(self, "customer_hierarchy_enabled")
            else None
        )
        _whopays_enabled=(
            self.whopays_enabled
            if hasattr(self, "whopays_enabled")
            else None
        )
        _whopays_default_payer=(
            self.whopays_default_payer
            if hasattr(self, "whopays_default_payer")
            else None
        )
        _allocation_settings=(
            self.allocation_settings
            if hasattr(self, "allocation_settings")
            else None
        )
        _default_payment_collection_method=(
            self.default_payment_collection_method
            if hasattr(self, "default_payment_collection_method")
            else None
        )
        _organization_address=(
            self.organization_address
            if hasattr(self, "organization_address")
            else None
        )
        _tax_configuration=(
            self.tax_configuration
            if hasattr(self, "tax_configuration")
            else None
        )
        _net_terms=(
            self.net_terms
            if hasattr(self, "net_terms")
            else None
        )
        _multi_frequency_enabled=(
            self.multi_frequency_enabled
            if hasattr(self, "multi_frequency_enabled")
            else None
        )
        _auto_renewals_enabled=(
            self.auto_renewals_enabled
            if hasattr(self, "auto_renewals_enabled")
            else None
        )
        _list_pricing_enabled=(
            self.list_pricing_enabled
            if hasattr(self, "list_pricing_enabled")
            else None
        )
        _planless_subscriptions_enabled=(
            self.planless_subscriptions_enabled
            if hasattr(self, "planless_subscriptions_enabled")
            else None
        )
        _portal_enabled=(
            self.portal_enabled
            if hasattr(self, "portal_enabled")
            else None
        )
        _test=(
            self.test
            if hasattr(self, "test")
            else None
        )
        _entitlements_enabled=(
            self.entitlements_enabled
            if hasattr(self, "entitlements_enabled")
            else None
        )
        _wallets_enabled=(
            self.wallets_enabled
            if hasattr(self, "wallets_enabled")
            else None
        )
        _accepted_payment_types=(
            self.accepted_payment_types
            if hasattr(self, "accepted_payment_types")
            else None
        )
        _additional_properties=self.additional_properties
        return (
            f"{self.__class__.__name__}("
            f"id={_id!r}, "
            f"name={_name!r}, "
            f"subdomain={_subdomain!r}, "
            f"currency={_currency!r}, "
            f"seller_id={_seller_id!r}, "
            f"non_primary_currencies={_non_primary_currencies!r}, "
            f"relationship_invoicing_enabled={_relationship_invoicing_enabled!r}, "
            f"schedule_subscription_cancellation_enabled={_schedule_subscription_cancellation_enabled!r}, "
            f"customer_hierarchy_enabled={_customer_hierarchy_enabled!r}, "
            f"whopays_enabled={_whopays_enabled!r}, "
            f"whopays_default_payer={_whopays_default_payer!r}, "
            f"allocation_settings={_allocation_settings!r}, "
            f"default_payment_collection_method={_default_payment_collection_method!r}, "
            f"organization_address={_organization_address!r}, "
            f"tax_configuration={_tax_configuration!r}, "
            f"net_terms={_net_terms!r}, "
            f"multi_frequency_enabled={_multi_frequency_enabled!r}, "
            f"auto_renewals_enabled={_auto_renewals_enabled!r}, "
            f"list_pricing_enabled={_list_pricing_enabled!r}, "
            f"planless_subscriptions_enabled={_planless_subscriptions_enabled!r}, "
            f"portal_enabled={_portal_enabled!r}, "
            f"test={_test!r}, "
            f"entitlements_enabled={_entitlements_enabled!r}, "
            f"wallets_enabled={_wallets_enabled!r}, "
            f"accepted_payment_types={_accepted_payment_types!r}, "
            f"additional_properties={_additional_properties!r}, "
            f")"
        )

    def __str__(self):
        """Return a human-readable string representation."""
        _id=(
            self.id
            if hasattr(self, "id")
            else None
        )
        _name=(
            self.name
            if hasattr(self, "name")
            else None
        )
        _subdomain=(
            self.subdomain
            if hasattr(self, "subdomain")
            else None
        )
        _currency=(
            self.currency
            if hasattr(self, "currency")
            else None
        )
        _seller_id=(
            self.seller_id
            if hasattr(self, "seller_id")
            else None
        )
        _non_primary_currencies=(
            self.non_primary_currencies
            if hasattr(self, "non_primary_currencies")
            else None
        )
        _relationship_invoicing_enabled=(
            self.relationship_invoicing_enabled
            if hasattr(self, "relationship_invoicing_enabled")
            else None
        )
        _schedule_subscription_cancellation_enabled=(
            self.schedule_subscription_cancellation_enabled
            if hasattr(self, "schedule_subscription_cancellation_enabled")
            else None
        )
        _customer_hierarchy_enabled=(
            self.customer_hierarchy_enabled
            if hasattr(self, "customer_hierarchy_enabled")
            else None
        )
        _whopays_enabled=(
            self.whopays_enabled
            if hasattr(self, "whopays_enabled")
            else None
        )
        _whopays_default_payer=(
            self.whopays_default_payer
            if hasattr(self, "whopays_default_payer")
            else None
        )
        _allocation_settings=(
            self.allocation_settings
            if hasattr(self, "allocation_settings")
            else None
        )
        _default_payment_collection_method=(
            self.default_payment_collection_method
            if hasattr(self, "default_payment_collection_method")
            else None
        )
        _organization_address=(
            self.organization_address
            if hasattr(self, "organization_address")
            else None
        )
        _tax_configuration=(
            self.tax_configuration
            if hasattr(self, "tax_configuration")
            else None
        )
        _net_terms=(
            self.net_terms
            if hasattr(self, "net_terms")
            else None
        )
        _multi_frequency_enabled=(
            self.multi_frequency_enabled
            if hasattr(self, "multi_frequency_enabled")
            else None
        )
        _auto_renewals_enabled=(
            self.auto_renewals_enabled
            if hasattr(self, "auto_renewals_enabled")
            else None
        )
        _list_pricing_enabled=(
            self.list_pricing_enabled
            if hasattr(self, "list_pricing_enabled")
            else None
        )
        _planless_subscriptions_enabled=(
            self.planless_subscriptions_enabled
            if hasattr(self, "planless_subscriptions_enabled")
            else None
        )
        _portal_enabled=(
            self.portal_enabled
            if hasattr(self, "portal_enabled")
            else None
        )
        _test=(
            self.test
            if hasattr(self, "test")
            else None
        )
        _entitlements_enabled=(
            self.entitlements_enabled
            if hasattr(self, "entitlements_enabled")
            else None
        )
        _wallets_enabled=(
            self.wallets_enabled
            if hasattr(self, "wallets_enabled")
            else None
        )
        _accepted_payment_types=(
            self.accepted_payment_types
            if hasattr(self, "accepted_payment_types")
            else None
        )
        _additional_properties=self.additional_properties
        return (
            f"{self.__class__.__name__}("
            f"id={_id!s}, "
            f"name={_name!s}, "
            f"subdomain={_subdomain!s}, "
            f"currency={_currency!s}, "
            f"seller_id={_seller_id!s}, "
            f"non_primary_currencies={_non_primary_currencies!s}, "
            f"relationship_invoicing_enabled={_relationship_invoicing_enabled!s}, "
            f"schedule_subscription_cancellation_enabled={_schedule_subscription_cancellation_enabled!s}, "
            f"customer_hierarchy_enabled={_customer_hierarchy_enabled!s}, "
            f"whopays_enabled={_whopays_enabled!s}, "
            f"whopays_default_payer={_whopays_default_payer!s}, "
            f"allocation_settings={_allocation_settings!s}, "
            f"default_payment_collection_method={_default_payment_collection_method!s}, "
            f"organization_address={_organization_address!s}, "
            f"tax_configuration={_tax_configuration!s}, "
            f"net_terms={_net_terms!s}, "
            f"multi_frequency_enabled={_multi_frequency_enabled!s}, "
            f"auto_renewals_enabled={_auto_renewals_enabled!s}, "
            f"list_pricing_enabled={_list_pricing_enabled!s}, "
            f"planless_subscriptions_enabled={_planless_subscriptions_enabled!s}, "
            f"portal_enabled={_portal_enabled!s}, "
            f"test={_test!s}, "
            f"entitlements_enabled={_entitlements_enabled!s}, "
            f"wallets_enabled={_wallets_enabled!s}, "
            f"accepted_payment_types={_accepted_payment_types!s}, "
            f"additional_properties={_additional_properties!s}, "
            f")"
        )
