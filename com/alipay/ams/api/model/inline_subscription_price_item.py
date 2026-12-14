import json
from com.alipay.ams.api.model.amount import Amount




class InlineSubscriptionPriceItem:
    def __init__(self):
        
        self.__price_id = None  # type: str
        self.__quantity = None  # type: int, none_type
        self.__payment_with_specified_amount = None  # type: Amount
        

    @property
    def price_id(self):
        """
        Recurring Price ID. Required for each supplied price item.
        """
        return self.__price_id

    @price_id.setter
    def price_id(self, value):
        self.__price_id = value
    @property
    def quantity(self):
        """
        Licensed quantity. Omit or send null for 1. For metered prices, omit or send null.
        """
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value
    @property
    def payment_with_specified_amount(self):
        """Gets the payment_with_specified_amount of this InlineSubscriptionPriceItem.
        
        """
        return self.__payment_with_specified_amount

    @payment_with_specified_amount.setter
    def payment_with_specified_amount(self, value):
        self.__payment_with_specified_amount = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "price_id") and self.price_id is not None:
            params['priceId'] = self.price_id
        if hasattr(self, "quantity") and self.quantity is not None:
            params['quantity'] = self.quantity
        if hasattr(self, "payment_with_specified_amount") and self.payment_with_specified_amount is not None:
            params['paymentWithSpecifiedAmount'] = self.payment_with_specified_amount
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'priceId' in response_body:
            self.__price_id = response_body['priceId']
        if 'quantity' in response_body:
            self.__quantity = response_body['quantity']
        if 'paymentWithSpecifiedAmount' in response_body:
            self.__payment_with_specified_amount = Amount()
            self.__payment_with_specified_amount.parse_rsp_body(response_body['paymentWithSpecifiedAmount'])
