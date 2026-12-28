import json
from com.alipay.ams.api.model.payment_method import PaymentMethod
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.env import Env
from com.alipay.ams.api.model.batch_payment_order import BatchPaymentOrder



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayBatchCreatePaymentSessionRequest(AlipayRequest):
    def __init__(self):
        super(AlipayBatchCreatePaymentSessionRequest, self).__init__("/ams/api/v1/payments/batchCreatePaymentSession") 

        self.__batch_payment_request_id = None  # type: str
        self.__product_code = None  # type: str
        self.__payment_method = None  # type: PaymentMethod
        self.__payment_amount = None  # type: Amount
        self.__merchant_account_id = None  # type: str
        self.__env = None  # type: Env
        self.__payment_redirect_url = None  # type: str
        self.__payment_notify_url = None  # type: str
        self.__order_list = None  # type: [BatchPaymentOrder]
        

    @property
    def batch_payment_request_id(self):
        """
        Required. Merchant batch request ID and idempotency key for session creation. Retry with the same ID and original parameters. Reusing the ID with different parameters returns REPEAT_REQ_INCONSISTENT. Retries do not extend session validity. See the retry and session expiry section. Maximum length: 64 characters.
        """
        return self.__batch_payment_request_id

    @batch_payment_request_id.setter
    def batch_payment_request_id(self, value):
        self.__batch_payment_request_id = value
    @property
    def product_code(self):
        """
        Required. Payment product code. Set to CASHIER_PAYMENT for Antom product validation.
        """
        return self.__product_code

    @product_code.setter
    def product_code(self, value):
        self.__product_code = value
    @property
    def payment_method(self):
        """Gets the payment_method of this AlipayBatchCreatePaymentSessionRequest.
        
        """
        return self.__payment_method

    @payment_method.setter
    def payment_method(self, value):
        self.__payment_method = value
    @property
    def payment_amount(self):
        """Gets the payment_amount of this AlipayBatchCreatePaymentSessionRequest.
        
        """
        return self.__payment_amount

    @payment_amount.setter
    def payment_amount(self, value):
        self.__payment_amount = value
    @property
    def merchant_account_id(self):
        """
        Merchant account ID. Required in Marketplace together with merchant.referenceMerchantId for every child order. May be omitted for other merchant types. This project covers Marketplace only. Maximum length: 32 characters.
        """
        return self.__merchant_account_id

    @merchant_account_id.setter
    def merchant_account_id(self, value):
        self.__merchant_account_id = value
    @property
    def env(self):
        """Gets the env of this AlipayBatchCreatePaymentSessionRequest.
        
        """
        return self.__env

    @env.setter
    def env(self, value):
        self.__env = value
    @property
    def payment_redirect_url(self):
        """
        Required. Merchant page URL to which the buyer is redirected after payment. Antom uses this URL through the cashier or client-side SDK. Reuses the paymentRedirectUrl definition of createPaymentSession. Maximum length: 2048 characters.
        """
        return self.__payment_redirect_url

    @payment_redirect_url.setter
    def payment_redirect_url(self, value):
        self.__payment_redirect_url = value
    @property
    def payment_notify_url(self):
        """
        Optional payment result notification URL. As with createPaymentSession, specify it in the request or configure it in Antom Dashboard to receive asynchronous notifications. The request value takes precedence. If neither URL is provided nor configured, the merchant can use batch payment inquiry to obtain the results. Maximum length: 2048 characters.
        """
        return self.__payment_notify_url

    @payment_notify_url.setter
    def payment_notify_url(self, value):
        self.__payment_notify_url = value
    @property
    def order_list(self):
        """
        Required. Child order list. Must be non-empty and contain no null elements. Maximum size: 10 elements. Used to create the batch session.
        """
        return self.__order_list

    @order_list.setter
    def order_list(self, value):
        self.__order_list = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "batch_payment_request_id") and self.batch_payment_request_id is not None:
            params['batchPaymentRequestId'] = self.batch_payment_request_id
        if hasattr(self, "product_code") and self.product_code is not None:
            params['productCode'] = self.product_code
        if hasattr(self, "payment_method") and self.payment_method is not None:
            params['paymentMethod'] = self.payment_method
        if hasattr(self, "payment_amount") and self.payment_amount is not None:
            params['paymentAmount'] = self.payment_amount
        if hasattr(self, "merchant_account_id") and self.merchant_account_id is not None:
            params['merchantAccountId'] = self.merchant_account_id
        if hasattr(self, "env") and self.env is not None:
            params['env'] = self.env
        if hasattr(self, "payment_redirect_url") and self.payment_redirect_url is not None:
            params['paymentRedirectUrl'] = self.payment_redirect_url
        if hasattr(self, "payment_notify_url") and self.payment_notify_url is not None:
            params['paymentNotifyUrl'] = self.payment_notify_url
        if hasattr(self, "order_list") and self.order_list is not None:
            params['orderList'] = self.order_list
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'batchPaymentRequestId' in response_body:
            self.__batch_payment_request_id = response_body['batchPaymentRequestId']
        if 'productCode' in response_body:
            self.__product_code = response_body['productCode']
        if 'paymentMethod' in response_body:
            self.__payment_method = PaymentMethod()
            self.__payment_method.parse_rsp_body(response_body['paymentMethod'])
        if 'paymentAmount' in response_body:
            self.__payment_amount = Amount()
            self.__payment_amount.parse_rsp_body(response_body['paymentAmount'])
        if 'merchantAccountId' in response_body:
            self.__merchant_account_id = response_body['merchantAccountId']
        if 'env' in response_body:
            self.__env = Env()
            self.__env.parse_rsp_body(response_body['env'])
        if 'paymentRedirectUrl' in response_body:
            self.__payment_redirect_url = response_body['paymentRedirectUrl']
        if 'paymentNotifyUrl' in response_body:
            self.__payment_notify_url = response_body['paymentNotifyUrl']
        if 'orderList' in response_body:
            self.__order_list = []
            for item in response_body['orderList']:
                obj = BatchPaymentOrder()
                obj.parse_rsp_body(item)
                self.__order_list.append(obj)
