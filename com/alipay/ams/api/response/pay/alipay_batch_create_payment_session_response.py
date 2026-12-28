import json
from com.alipay.ams.api.model.result import Result



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayBatchCreatePaymentSessionResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__payment_session_id = None  # type: str
        self.__payment_session_data = None  # type: str
        self.__payment_session_expiry_time = None  # type: str
        self.__normal_url = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayBatchCreatePaymentSessionResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def payment_session_id(self):
        """
        Payment session ID. Required in a successful response when result.resultStatus is S; omitted for F or U. Maximum length: 64 characters.
        """
        return self.__payment_session_id

    @payment_session_id.setter
    def payment_session_id(self, value):
        self.__payment_session_id = value
    @property
    def payment_session_data(self):
        """
        Payment session data. Required in a successful response when result.resultStatus is S; omitted for F or U. Maximum length: 4096 characters.
        """
        return self.__payment_session_data

    @payment_session_data.setter
    def payment_session_data(self, value):
        self.__payment_session_data = value
    @property
    def payment_session_expiry_time(self):
        """
        Payment session expiration time. Required when result.resultStatus is S; omitted for F or U. Semantically a Datetime, encoded as a String in JSON and the gateway, using ISO 8601 with a time zone.
        """
        return self.__payment_session_expiry_time

    @payment_session_expiry_time.setter
    def payment_session_expiry_time(self, value):
        self.__payment_session_expiry_time = value
    @property
    def normal_url(self):
        """
        Cashier redirect URL. This release supports CHECKOUT_PAYMENT (CKP) only. Required when result.resultStatus is S; omitted for F or U. A successful response missing this URL must not be treated as a normal CKP response. Non-CKP standalone SDK integration is outside this release; paymentSessionData does not imply that such a scenario is supported. Maximum length: 2048 characters.
        """
        return self.__normal_url

    @normal_url.setter
    def normal_url(self, value):
        self.__normal_url = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "payment_session_id") and self.payment_session_id is not None:
            params['paymentSessionId'] = self.payment_session_id
        if hasattr(self, "payment_session_data") and self.payment_session_data is not None:
            params['paymentSessionData'] = self.payment_session_data
        if hasattr(self, "payment_session_expiry_time") and self.payment_session_expiry_time is not None:
            params['paymentSessionExpiryTime'] = self.payment_session_expiry_time
        if hasattr(self, "normal_url") and self.normal_url is not None:
            params['normalUrl'] = self.normal_url
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayBatchCreatePaymentSessionResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'paymentSessionId' in response_body:
            self.__payment_session_id = response_body['paymentSessionId']
        if 'paymentSessionData' in response_body:
            self.__payment_session_data = response_body['paymentSessionData']
        if 'paymentSessionExpiryTime' in response_body:
            self.__payment_session_expiry_time = response_body['paymentSessionExpiryTime']
        if 'normalUrl' in response_body:
            self.__normal_url = response_body['normalUrl']
