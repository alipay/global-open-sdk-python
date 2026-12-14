import json
from com.alipay.ams.api.model.subscription_retry_group import SubscriptionRetryGroup
from com.alipay.ams.api.model.subscription_retry_group import SubscriptionRetryGroup




class SubscriptionRetryConfig:
    def __init__(self):
        
        self.__card = None  # type: SubscriptionRetryGroup
        self.__non_card = None  # type: SubscriptionRetryGroup
        self.__subscription_final_status = None  # type: str
        self.__invoice_final_status = None  # type: str
        self.__reactivation_condition = None  # type: str, none_type
        

    @property
    def card(self):
        """Gets the card of this SubscriptionRetryConfig.
        
        """
        return self.__card

    @card.setter
    def card(self, value):
        self.__card = value
    @property
    def non_card(self):
        """Gets the non_card of this SubscriptionRetryConfig.
        
        """
        return self.__non_card

    @non_card.setter
    def non_card(self, value):
        self.__non_card = value
    @property
    def subscription_final_status(self):
        """
        Subscription action after retries end: TERMINATED or PAST_DUE. Unknown response values remain unchanged.
        """
        return self.__subscription_final_status

    @subscription_final_status.setter
    def subscription_final_status(self, value):
        self.__subscription_final_status = value
    @property
    def invoice_final_status(self):
        """
        Invoice action after retries end. Use VOID or UNCOLLECTIBLE with TERMINATED; use UNCOLLECTIBLE or OPEN with PAST_DUE.
        """
        return self.__invoice_final_status

    @invoice_final_status.setter
    def invoice_final_status(self, value):
        self.__invoice_final_status = value
    @property
    def reactivation_condition(self):
        """
        Recovery choice for PAST_DUE: LATEST_INVOICE_PAID or ALL_INVOICES_PAID. For TERMINATED, omit or send null to clear it.
        """
        return self.__reactivation_condition

    @reactivation_condition.setter
    def reactivation_condition(self, value):
        self.__reactivation_condition = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "card") and self.card is not None:
            params['card'] = self.card
        if hasattr(self, "non_card") and self.non_card is not None:
            params['nonCard'] = self.non_card
        if hasattr(self, "subscription_final_status") and self.subscription_final_status is not None:
            params['subscriptionFinalStatus'] = self.subscription_final_status
        if hasattr(self, "invoice_final_status") and self.invoice_final_status is not None:
            params['invoiceFinalStatus'] = self.invoice_final_status
        if hasattr(self, "reactivation_condition") and self.reactivation_condition is not None:
            params['reactivationCondition'] = self.reactivation_condition
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'card' in response_body:
            self.__card = SubscriptionRetryGroup()
            self.__card.parse_rsp_body(response_body['card'])
        if 'nonCard' in response_body:
            self.__non_card = SubscriptionRetryGroup()
            self.__non_card.parse_rsp_body(response_body['nonCard'])
        if 'subscriptionFinalStatus' in response_body:
            self.__subscription_final_status = response_body['subscriptionFinalStatus']
        if 'invoiceFinalStatus' in response_body:
            self.__invoice_final_status = response_body['invoiceFinalStatus']
        if 'reactivationCondition' in response_body:
            self.__reactivation_condition = response_body['reactivationCondition']
