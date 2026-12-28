import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayRiskSendAccountResultRequest(AlipayRequest):
    def __init__(self):
        super(AlipayRiskSendAccountResultRequest, self).__init__("/ams/api/v1/risk/accounts/sendAccountResult") 

        self.__evaluation_request_id = None  # type: str
        self.__merchant_action = None  # type: str
        

    @property
    def evaluation_request_id(self):
        """
        Unique evaluation ID. Reuse the same ID for retries and the associated action report. Maximum length: 64 characters.
        """
        return self.__evaluation_request_id

    @evaluation_request_id.setter
    def evaluation_request_id(self, value):
        self.__evaluation_request_id = value
    @property
    def merchant_action(self):
        """
        Merchant action: ALLOWED, RESTRICTED or BLOCKED. Repeating a different action for the same evaluation returns REPEAT_REQ_INCONSISTENT. Maximum length: 32 characters.
        """
        return self.__merchant_action

    @merchant_action.setter
    def merchant_action(self, value):
        self.__merchant_action = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "evaluation_request_id") and self.evaluation_request_id is not None:
            params['evaluationRequestId'] = self.evaluation_request_id
        if hasattr(self, "merchant_action") and self.merchant_action is not None:
            params['merchantAction'] = self.merchant_action
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'evaluationRequestId' in response_body:
            self.__evaluation_request_id = response_body['evaluationRequestId']
        if 'merchantAction' in response_body:
            self.__merchant_action = response_body['merchantAction']
