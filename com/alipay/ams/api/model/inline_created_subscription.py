import json
from com.alipay.ams.api.model.inline_created_subscription_item import InlineCreatedSubscriptionItem
from com.alipay.ams.api.model.billing_discount import BillingDiscount




class InlineCreatedSubscription:
    def __init__(self):
        
        self.__subscription_id = None  # type: str
        self.__customer_id = None  # type: str
        self.__invoice_id = None  # type: str
        self.__status = None  # type: str
        self.__current_period_start = None  # type: str
        self.__current_period_end = None  # type: str
        self.__billing_cycle_anchor = None  # type: str
        self.__trial_start = None  # type: str
        self.__trial_end = None  # type: str
        self.__description = None  # type: str
        self.__collection_method = None  # type: str
        self.__subscription_notify_url = None  # type: str
        self.__send_receipt = None  # type: bool
        self.__subscription_items = None  # type: [InlineCreatedSubscriptionItem]
        self.__discounts = None  # type: [BillingDiscount]
        

    @property
    def subscription_id(self):
        """
        Created Subscription identity, required when subscription is returned. Never duplicated at the inline top level.
        """
        return self.__subscription_id

    @subscription_id.setter
    def subscription_id(self, value):
        self.__subscription_id = value
    @property
    def customer_id(self):
        """
        Present on a normal creation snapshot. Identifies the Customer.
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def invoice_id(self):
        """
        Present when creation returns an opening Invoice ID. Automatic-collection free trials omit this field.
        """
        return self.__invoice_id

    @invoice_id.setter
    def invoice_id(self, value):
        self.__invoice_id = value
    @property
    def status(self):
        """
        Present on a normal creation snapshot. A new automatic-collection Subscription starts INCOMPLETE. Use inquiry for later lifecycle states. TERMINATED is a terminal Subscription state.
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value
    @property
    def current_period_start(self):
        """
        Present when creation has populated the period start.
        """
        return self.__current_period_start

    @current_period_start.setter
    def current_period_start(self, value):
        self.__current_period_start = value
    @property
    def current_period_end(self):
        """
        Period end captured by creation, when populated.
        """
        return self.__current_period_end

    @current_period_end.setter
    def current_period_end(self, value):
        self.__current_period_end = value
    @property
    def billing_cycle_anchor(self):
        """
        Present when populated in the creation snapshot. Billing derives the anchor.
        """
        return self.__billing_cycle_anchor

    @billing_cycle_anchor.setter
    def billing_cycle_anchor(self, value):
        self.__billing_cycle_anchor = value
    @property
    def trial_start(self):
        """
        Trial start when populated by the creation result.
        """
        return self.__trial_start

    @trial_start.setter
    def trial_start(self, value):
        self.__trial_start = value
    @property
    def trial_end(self):
        """
        Trial end when populated by the creation result.
        """
        return self.__trial_end

    @trial_end.setter
    def trial_end(self, value):
        self.__trial_end = value
    @property
    def description(self):
        """
        Creation description echo when populated.
        """
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value
    @property
    def collection_method(self):
        """
        Present on a normal creation snapshot. Inline creation uses CHARGE_AUTOMATICALLY.
        """
        return self.__collection_method

    @collection_method.setter
    def collection_method(self, value):
        self.__collection_method = value
    @property
    def subscription_notify_url(self):
        """
        Subscription-notification destination captured by creation, when populated.
        """
        return self.__subscription_notify_url

    @subscription_notify_url.setter
    def subscription_notify_url(self, value):
        self.__subscription_notify_url = value
    @property
    def send_receipt(self):
        """
        Optional Boolean creation receipt preference; explicit false remains false. Omission/null omits the response member. Receipt issuance and email delivery are separate.
        """
        return self.__send_receipt

    @send_receipt.setter
    def send_receipt(self, value):
        self.__send_receipt = value
    @property
    def subscription_items(self):
        """
        Present for a normal creation snapshot. Returns the complete set of created items from this request, up to 20 items.
        """
        return self.__subscription_items

    @subscription_items.setter
    def subscription_items(self, value):
        self.__subscription_items = value
    @property
    def discounts(self):
        """
        Present when Billing returns the submitted discount selection. Maximum size: 1. Use the invoice to determine whether a discount was applied.
        """
        return self.__discounts

    @discounts.setter
    def discounts(self, value):
        self.__discounts = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "subscription_id") and self.subscription_id is not None:
            params['subscriptionId'] = self.subscription_id
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "invoice_id") and self.invoice_id is not None:
            params['invoiceId'] = self.invoice_id
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        if hasattr(self, "current_period_start") and self.current_period_start is not None:
            params['currentPeriodStart'] = self.current_period_start
        if hasattr(self, "current_period_end") and self.current_period_end is not None:
            params['currentPeriodEnd'] = self.current_period_end
        if hasattr(self, "billing_cycle_anchor") and self.billing_cycle_anchor is not None:
            params['billingCycleAnchor'] = self.billing_cycle_anchor
        if hasattr(self, "trial_start") and self.trial_start is not None:
            params['trialStart'] = self.trial_start
        if hasattr(self, "trial_end") and self.trial_end is not None:
            params['trialEnd'] = self.trial_end
        if hasattr(self, "description") and self.description is not None:
            params['description'] = self.description
        if hasattr(self, "collection_method") and self.collection_method is not None:
            params['collectionMethod'] = self.collection_method
        if hasattr(self, "subscription_notify_url") and self.subscription_notify_url is not None:
            params['subscriptionNotifyUrl'] = self.subscription_notify_url
        if hasattr(self, "send_receipt") and self.send_receipt is not None:
            params['sendReceipt'] = self.send_receipt
        if hasattr(self, "subscription_items") and self.subscription_items is not None:
            params['subscriptionItems'] = self.subscription_items
        if hasattr(self, "discounts") and self.discounts is not None:
            params['discounts'] = self.discounts
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'subscriptionId' in response_body:
            self.__subscription_id = response_body['subscriptionId']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'invoiceId' in response_body:
            self.__invoice_id = response_body['invoiceId']
        if 'status' in response_body:
            self.__status = response_body['status']
        if 'currentPeriodStart' in response_body:
            self.__current_period_start = response_body['currentPeriodStart']
        if 'currentPeriodEnd' in response_body:
            self.__current_period_end = response_body['currentPeriodEnd']
        if 'billingCycleAnchor' in response_body:
            self.__billing_cycle_anchor = response_body['billingCycleAnchor']
        if 'trialStart' in response_body:
            self.__trial_start = response_body['trialStart']
        if 'trialEnd' in response_body:
            self.__trial_end = response_body['trialEnd']
        if 'description' in response_body:
            self.__description = response_body['description']
        if 'collectionMethod' in response_body:
            self.__collection_method = response_body['collectionMethod']
        if 'subscriptionNotifyUrl' in response_body:
            self.__subscription_notify_url = response_body['subscriptionNotifyUrl']
        if 'sendReceipt' in response_body:
            self.__send_receipt = response_body['sendReceipt']
        if 'subscriptionItems' in response_body:
            self.__subscription_items = []
            for item in response_body['subscriptionItems']:
                obj = InlineCreatedSubscriptionItem()
                obj.parse_rsp_body(item)
                self.__subscription_items.append(obj)
        if 'discounts' in response_body:
            self.__discounts = []
            for item in response_body['discounts']:
                obj = BillingDiscount()
                obj.parse_rsp_body(item)
                self.__discounts.append(obj)
