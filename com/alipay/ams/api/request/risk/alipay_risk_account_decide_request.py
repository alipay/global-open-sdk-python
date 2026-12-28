import json
from com.alipay.ams.api.model.account_risk_customer import AccountRiskCustomer
from com.alipay.ams.api.model.account_risk_env import AccountRiskEnv



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayRiskAccountDecideRequest(AlipayRequest):
    def __init__(self):
        super(AlipayRiskAccountDecideRequest, self).__init__("/ams/api/v1/risk/accounts/decide") 

        self.__evaluation_request_id = None  # type: str
        self.__event_type = None  # type: str
        self.__customer = None  # type: AccountRiskCustomer
        self.__env = None  # type: AccountRiskEnv
        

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
    def event_type(self):
        """
        Account event: REGISTRATION or LOGIN. Maximum length: 32 characters.
        """
        return self.__event_type

    @event_type.setter
    def event_type(self, value):
        self.__event_type = value
    @property
    def customer(self):
        """Gets the customer of this AlipayRiskAccountDecideRequest.
        
        """
        return self.__customer

    @customer.setter
    def customer(self, value):
        self.__customer = value
    @property
    def env(self):
        """Gets the env of this AlipayRiskAccountDecideRequest.
        
        """
        return self.__env

    @env.setter
    def env(self, value):
        self.__env = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "evaluation_request_id") and self.evaluation_request_id is not None:
            params['evaluationRequestId'] = self.evaluation_request_id
        if hasattr(self, "event_type") and self.event_type is not None:
            params['eventType'] = self.event_type
        if hasattr(self, "customer") and self.customer is not None:
            params['customer'] = self.customer
        if hasattr(self, "env") and self.env is not None:
            params['env'] = self.env
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'evaluationRequestId' in response_body:
            self.__evaluation_request_id = response_body['evaluationRequestId']
        if 'eventType' in response_body:
            self.__event_type = response_body['eventType']
        if 'customer' in response_body:
            self.__customer = AccountRiskCustomer()
            self.__customer.parse_rsp_body(response_body['customer'])
        if 'env' in response_body:
            self.__env = AccountRiskEnv()
            self.__env.parse_rsp_body(response_body['env'])
