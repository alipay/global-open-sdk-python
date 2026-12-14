import json
from com.alipay.ams.api.model.inline_subscription_address import InlineSubscriptionAddress
from com.alipay.ams.api.model.inline_subscription_address import InlineSubscriptionAddress




class InlineSubscriptionCustomerDetails:
    def __init__(self):
        
        self.__billing_address = None  # type: InlineSubscriptionAddress
        self.__shipping_address = None  # type: InlineSubscriptionAddress
        

    @property
    def billing_address(self):
        """Gets the billing_address of this InlineSubscriptionCustomerDetails.
        
        """
        return self.__billing_address

    @billing_address.setter
    def billing_address(self, value):
        self.__billing_address = value
    @property
    def shipping_address(self):
        """Gets the shipping_address of this InlineSubscriptionCustomerDetails.
        
        """
        return self.__shipping_address

    @shipping_address.setter
    def shipping_address(self, value):
        self.__shipping_address = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "billing_address") and self.billing_address is not None:
            params['billingAddress'] = self.billing_address
        if hasattr(self, "shipping_address") and self.shipping_address is not None:
            params['shippingAddress'] = self.shipping_address
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'billingAddress' in response_body:
            self.__billing_address = InlineSubscriptionAddress()
            self.__billing_address.parse_rsp_body(response_body['billingAddress'])
        if 'shippingAddress' in response_body:
            self.__shipping_address = InlineSubscriptionAddress()
            self.__shipping_address.parse_rsp_body(response_body['shippingAddress'])
