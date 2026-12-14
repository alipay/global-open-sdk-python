import json
from com.alipay.ams.api.model.inline_subscription_price_item import InlineSubscriptionPriceItem
from com.alipay.ams.api.model.inline_subscription_trial_settings import InlineSubscriptionTrialSettings
from com.alipay.ams.api.model.billing_discount import BillingDiscount
from com.alipay.ams.api.model.automatic_tax import AutomaticTax
from com.alipay.ams.api.model.inline_subscription_customer_details import InlineSubscriptionCustomerDetails




class InlinePaySubscription:
    def __init__(self):
        
        self.__customer_id = None  # type: str, none_type
        self.__customer_email = None  # type: str, none_type
        self.__price_items = None  # type: [InlineSubscriptionPriceItem], none_type
        self.__trial_settings = None  # type: InlineSubscriptionTrialSettings
        self.__payment_behavior = None  # type: str, none_type
        self.__collection_method = None  # type: str, none_type
        self.__cancel_at_period_end = None  # type: bool, none_type
        self.__description = None  # type: str, none_type
        self.__discounts = None  # type: [BillingDiscount], none_type
        self.__subscription_notify_url = None  # type: str, none_type
        self.__automatic_tax = None  # type: AutomaticTax
        self.__tax_calculation_id = None  # type: str, none_type
        self.__send_receipt = None  # type: bool, none_type
        self.__customer_details = None  # type: InlineSubscriptionCustomerDetails
        

    @property
    def customer_id(self):
        """
        Optional existing merchant-owned Customer ID (64 characters); takes precedence over email. Null equals omission.
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def customer_email(self):
        """
        Optional customer email (256 characters), personal data. Null equals omission; duplicate active email requires using the existing Customer ID.
        """
        return self.__customer_email

    @customer_email.setter
    def customer_email(self, value):
        self.__customer_email = value
    @property
    def price_items(self):
        """
        Inline requires 1–20 non-null active recurring price items. Do not mix metered and licensed prices.
        """
        return self.__price_items

    @price_items.setter
    def price_items(self, value):
        self.__price_items = value
    @property
    def trial_settings(self):
        """Gets the trial_settings of this InlinePaySubscription.
        
        """
        return self.__trial_settings

    @trial_settings.setter
    def trial_settings(self, value):
        self.__trial_settings = value
    @property
    def payment_behavior(self):
        """
        ALLOW_INCOMPLETE (omission/null default), ERROR_IF_INCOMPLETE or PENDING_IF_INCOMPLETE. Create and pay commit separately; payment failure does not roll back creation.
        """
        return self.__payment_behavior

    @payment_behavior.setter
    def payment_behavior(self, value):
        self.__payment_behavior = value
    @property
    def collection_method(self):
        """
        Only CHARGE_AUTOMATICALLY is supported. Omission or null selects that value. SEND_INVOICE returns OPERATION_NOT_SUPPORTED/F before creation or payment. Other values return PARAM_ILLEGAL/F.
        """
        return self.__collection_method

    @collection_method.setter
    def collection_method(self, value):
        self.__collection_method = value
    @property
    def cancel_at_period_end(self):
        """
        Send true to request cancellation at the end of the billing period. False, omission or null leaves period-end cancellation unset.
        """
        return self.__cancel_at_period_end

    @cancel_at_period_end.setter
    def cancel_at_period_end(self, value):
        self.__cancel_at_period_end = value
    @property
    def description(self):
        """
        Optional creation description, up to 500 characters; omit/null leaves unset. Do not include personal data or HTML.
        """
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value
    @property
    def discounts(self):
        """
        Optional selection of up to one coupon/promotion code. Omission, null or [] means no discount.
        """
        return self.__discounts

    @discounts.setter
    def discounts(self, value):
        self.__discounts = value
    @property
    def subscription_notify_url(self):
        """
        Optional HTTPS lifecycle notification URL, up to 512 characters; omission/null uses existing notification configuration. Adds no notification behavior.
        """
        return self.__subscription_notify_url

    @subscription_notify_url.setter
    def subscription_notify_url(self, value):
        self.__subscription_notify_url = value
    @property
    def automatic_tax(self):
        """Gets the automatic_tax of this InlinePaySubscription.
        
        """
        return self.__automatic_tax

    @automatic_tax.setter
    def automatic_tax(self, value):
        self.__automatic_tax = value
    @property
    def tax_calculation_id(self):
        """
        Required when automaticTax.enabled is true. Use the identifier from the existing Tax calculation operation. A missing ID in that case returns TAX_CALCULATION_REJECTED/F. Omit or send null otherwise.
        """
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value
    @property
    def send_receipt(self):
        """
        True allows eligible receipt emails and false suppresses them. Omission or null allows eligible receipt emails by default. Receipt record creation and delivery are separate.
        """
        return self.__send_receipt

    @send_receipt.setter
    def send_receipt(self, value):
        self.__send_receipt = value
    @property
    def customer_details(self):
        """Gets the customer_details of this InlinePaySubscription.
        
        """
        return self.__customer_details

    @customer_details.setter
    def customer_details(self, value):
        self.__customer_details = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "customer_email") and self.customer_email is not None:
            params['customerEmail'] = self.customer_email
        if hasattr(self, "price_items") and self.price_items is not None:
            params['priceItems'] = self.price_items
        if hasattr(self, "trial_settings") and self.trial_settings is not None:
            params['trialSettings'] = self.trial_settings
        if hasattr(self, "payment_behavior") and self.payment_behavior is not None:
            params['paymentBehavior'] = self.payment_behavior
        if hasattr(self, "collection_method") and self.collection_method is not None:
            params['collectionMethod'] = self.collection_method
        if hasattr(self, "cancel_at_period_end") and self.cancel_at_period_end is not None:
            params['cancelAtPeriodEnd'] = self.cancel_at_period_end
        if hasattr(self, "description") and self.description is not None:
            params['description'] = self.description
        if hasattr(self, "discounts") and self.discounts is not None:
            params['discounts'] = self.discounts
        if hasattr(self, "subscription_notify_url") and self.subscription_notify_url is not None:
            params['subscriptionNotifyUrl'] = self.subscription_notify_url
        if hasattr(self, "automatic_tax") and self.automatic_tax is not None:
            params['automaticTax'] = self.automatic_tax
        if hasattr(self, "tax_calculation_id") and self.tax_calculation_id is not None:
            params['taxCalculationId'] = self.tax_calculation_id
        if hasattr(self, "send_receipt") and self.send_receipt is not None:
            params['sendReceipt'] = self.send_receipt
        if hasattr(self, "customer_details") and self.customer_details is not None:
            params['customerDetails'] = self.customer_details
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'customerEmail' in response_body:
            self.__customer_email = response_body['customerEmail']
        if 'priceItems' in response_body:
            self.__price_items = []
            for item in response_body['priceItems']:
                obj = InlineSubscriptionPriceItem()
                obj.parse_rsp_body(item)
                self.__price_items.append(obj)
        if 'trialSettings' in response_body:
            self.__trial_settings = InlineSubscriptionTrialSettings()
            self.__trial_settings.parse_rsp_body(response_body['trialSettings'])
        if 'paymentBehavior' in response_body:
            self.__payment_behavior = response_body['paymentBehavior']
        if 'collectionMethod' in response_body:
            self.__collection_method = response_body['collectionMethod']
        if 'cancelAtPeriodEnd' in response_body:
            self.__cancel_at_period_end = response_body['cancelAtPeriodEnd']
        if 'description' in response_body:
            self.__description = response_body['description']
        if 'discounts' in response_body:
            self.__discounts = []
            for item in response_body['discounts']:
                obj = BillingDiscount()
                obj.parse_rsp_body(item)
                self.__discounts.append(obj)
        if 'subscriptionNotifyUrl' in response_body:
            self.__subscription_notify_url = response_body['subscriptionNotifyUrl']
        if 'automaticTax' in response_body:
            self.__automatic_tax = AutomaticTax()
            self.__automatic_tax.parse_rsp_body(response_body['automaticTax'])
        if 'taxCalculationId' in response_body:
            self.__tax_calculation_id = response_body['taxCalculationId']
        if 'sendReceipt' in response_body:
            self.__send_receipt = response_body['sendReceipt']
        if 'customerDetails' in response_body:
            self.__customer_details = InlineSubscriptionCustomerDetails()
            self.__customer_details.parse_rsp_body(response_body['customerDetails'])
