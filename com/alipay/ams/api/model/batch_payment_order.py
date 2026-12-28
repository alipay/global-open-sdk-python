import json
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.settlement_strategy import SettlementStrategy
from com.alipay.ams.api.model.merchant import Merchant
from com.alipay.ams.api.model.buyer import Buyer




class BatchPaymentOrder:
    def __init__(self):
        
        self.__payment_request_id = None  # type: str
        self.__reference_order_id = None  # type: str
        self.__order_description = None  # type: str
        self.__order_amount = None  # type: Amount
        self.__settlement_strategy = None  # type: SettlementStrategy
        self.__merchant = None  # type: Merchant
        self.__buyer = None  # type: Buyer
        

    @property
    def payment_request_id(self):
        """
        Required. Merchant child payment request ID. Each child order in the batch must have a distinct ID, including orders from different sub-merchants. Keep the ID unchanged when retrying the original request. The ID identifies the child payment and correlates its notifyPayment notification. Session creation uses batchPaymentRequestId as its idempotency key. Any duplicate child ID within the batch causes the entire request to be rejected with PARAM_ILLEGAL before child orders are created. Maximum length: 64 characters.
        """
        return self.__payment_request_id

    @payment_request_id.setter
    def payment_request_id(self, value):
        self.__payment_request_id = value
    @property
    def reference_order_id(self):
        """
        Required. Merchant order ID used for order correlation. Maximum length: 64 characters.
        """
        return self.__reference_order_id

    @reference_order_id.setter
    def reference_order_id(self, value):
        self.__reference_order_id = value
    @property
    def order_description(self):
        """
        Required. Order description used for order display. Maximum length: 256 characters.
        """
        return self.__order_description

    @order_description.setter
    def order_description(self, value):
        self.__order_description = value
    @property
    def order_amount(self):
        """Gets the order_amount of this BatchPaymentOrder.
        
        """
        return self.__order_amount

    @order_amount.setter
    def order_amount(self, value):
        self.__order_amount = value
    @property
    def settlement_strategy(self):
        """Gets the settlement_strategy of this BatchPaymentOrder.
        
        """
        return self.__settlement_strategy

    @settlement_strategy.setter
    def settlement_strategy(self, value):
        self.__settlement_strategy = value
    @property
    def merchant(self):
        """Gets the merchant of this BatchPaymentOrder.
        
        """
        return self.__merchant

    @merchant.setter
    def merchant(self, value):
        self.__merchant = value
    @property
    def buyer(self):
        """Gets the buyer of this BatchPaymentOrder.
        
        """
        return self.__buyer

    @buyer.setter
    def buyer(self, value):
        self.__buyer = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "payment_request_id") and self.payment_request_id is not None:
            params['paymentRequestId'] = self.payment_request_id
        if hasattr(self, "reference_order_id") and self.reference_order_id is not None:
            params['referenceOrderId'] = self.reference_order_id
        if hasattr(self, "order_description") and self.order_description is not None:
            params['orderDescription'] = self.order_description
        if hasattr(self, "order_amount") and self.order_amount is not None:
            params['orderAmount'] = self.order_amount
        if hasattr(self, "settlement_strategy") and self.settlement_strategy is not None:
            params['settlementStrategy'] = self.settlement_strategy
        if hasattr(self, "merchant") and self.merchant is not None:
            params['merchant'] = self.merchant
        if hasattr(self, "buyer") and self.buyer is not None:
            params['buyer'] = self.buyer
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'paymentRequestId' in response_body:
            self.__payment_request_id = response_body['paymentRequestId']
        if 'referenceOrderId' in response_body:
            self.__reference_order_id = response_body['referenceOrderId']
        if 'orderDescription' in response_body:
            self.__order_description = response_body['orderDescription']
        if 'orderAmount' in response_body:
            self.__order_amount = Amount()
            self.__order_amount.parse_rsp_body(response_body['orderAmount'])
        if 'settlementStrategy' in response_body:
            self.__settlement_strategy = SettlementStrategy()
            self.__settlement_strategy.parse_rsp_body(response_body['settlementStrategy'])
        if 'merchant' in response_body:
            self.__merchant = Merchant()
            self.__merchant.parse_rsp_body(response_body['merchant'])
        if 'buyer' in response_body:
            self.__buyer = Buyer()
            self.__buyer.parse_rsp_body(response_body['buyer'])
