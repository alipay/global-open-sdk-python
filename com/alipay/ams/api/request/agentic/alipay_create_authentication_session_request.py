import json
from com.alipay.ams.api.model.agentic_agent_info import AgenticAgentInfo
from com.alipay.ams.api.model.agentic_payment_method import AgenticPaymentMethod
from com.alipay.ams.api.model.agentic_mandate import AgenticMandate
from com.alipay.ams.api.model.env import Env



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayCreateAuthenticationSessionRequest(AlipayRequest):
    def __init__(self):
        super(AlipayCreateAuthenticationSessionRequest, self).__init__("/ams/api/v1/agenticPayment/createAuthenticationSession") 

        self.__authentication_request_id = None  # type: str
        self.__user_login_id = None  # type: str
        self.__agent = None  # type: AgenticAgentInfo
        self.__bind_on_authorize = None  # type: bool
        self.__payment_method = None  # type: AgenticPaymentMethod
        self.__purchase_type = None  # type: str
        self.__mandate = None  # type: AgenticMandate
        self.__redirect_url = None  # type: str
        self.__env = None  # type: Env
        self.__user_region = None  # type: str
        self.__authentication_notification_url = None  # type: str
        

    @property
    def authentication_request_id(self):
        """
        Authentication/authorization correlation identifier. No deduplication or replay guarantee. Use a new authenticationRequestId to create a new session.
        """
        return self.__authentication_request_id

    @authentication_request_id.setter
    def authentication_request_id(self, value):
        self.__authentication_request_id = value
    @property
    def user_login_id(self):
        """
        Email address of the user. Maximum length: 64 characters.
        """
        return self.__user_login_id

    @user_login_id.setter
    def user_login_id(self, value):
        self.__user_login_id = value
    @property
    def agent(self):
        """Gets the agent of this AlipayCreateAuthenticationSessionRequest.
        
        """
        return self.__agent

    @agent.setter
    def agent(self, value):
        self.__agent = value
    @property
    def bind_on_authorize(self):
        """
        Whether to bind a payment method during authorization. Only A+ payment methods support this option.
        """
        return self.__bind_on_authorize

    @bind_on_authorize.setter
    def bind_on_authorize(self, value):
        self.__bind_on_authorize = value
    @property
    def payment_method(self):
        """Gets the payment_method of this AlipayCreateAuthenticationSessionRequest.
        
        """
        return self.__payment_method

    @payment_method.setter
    def payment_method(self, value):
        self.__payment_method = value
    @property
    def purchase_type(self):
        """
        Purchase type: IMMEDIATE for an in-session transaction or AUTONOMOUS for a delegated purchase. Maximum length: 64 characters.
        """
        return self.__purchase_type

    @purchase_type.setter
    def purchase_type(self, value):
        self.__purchase_type = value
    @property
    def mandate(self):
        """Gets the mandate of this AlipayCreateAuthenticationSessionRequest.
        
        """
        return self.__mandate

    @mandate.setter
    def mandate(self, value):
        self.__mandate = value
    @property
    def redirect_url(self):
        """
        URL to redirect the user to after completing the session. Maximum length: 2048 characters.
        """
        return self.__redirect_url

    @redirect_url.setter
    def redirect_url(self, value):
        self.__redirect_url = value
    @property
    def env(self):
        """Gets the env of this AlipayCreateAuthenticationSessionRequest.
        
        """
        return self.__env

    @env.setter
    def env(self, value):
        self.__env = value
    @property
    def user_region(self):
        """
        Optional user country or region for authentication with or without binding. Use an uppercase ISO 3166-1 alpha-2 code. Maximum length: 2 characters.
        """
        return self.__user_region

    @user_region.setter
    def user_region(self, value):
        self.__user_region = value
    @property
    def authentication_notification_url(self):
        """
        HTTPS URL for authorization-result notifications. If omitted, obtain the result through inquireAuthentication. Maximum length: 2048 characters.
        """
        return self.__authentication_notification_url

    @authentication_notification_url.setter
    def authentication_notification_url(self, value):
        self.__authentication_notification_url = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "authentication_request_id") and self.authentication_request_id is not None:
            params['authenticationRequestId'] = self.authentication_request_id
        if hasattr(self, "user_login_id") and self.user_login_id is not None:
            params['userLoginId'] = self.user_login_id
        if hasattr(self, "agent") and self.agent is not None:
            params['agent'] = self.agent
        if hasattr(self, "bind_on_authorize") and self.bind_on_authorize is not None:
            params['bindOnAuthorize'] = self.bind_on_authorize
        if hasattr(self, "payment_method") and self.payment_method is not None:
            params['paymentMethod'] = self.payment_method
        if hasattr(self, "purchase_type") and self.purchase_type is not None:
            params['purchaseType'] = self.purchase_type
        if hasattr(self, "mandate") and self.mandate is not None:
            params['mandate'] = self.mandate
        if hasattr(self, "redirect_url") and self.redirect_url is not None:
            params['redirectUrl'] = self.redirect_url
        if hasattr(self, "env") and self.env is not None:
            params['env'] = self.env
        if hasattr(self, "user_region") and self.user_region is not None:
            params['userRegion'] = self.user_region
        if hasattr(self, "authentication_notification_url") and self.authentication_notification_url is not None:
            params['authenticationNotificationUrl'] = self.authentication_notification_url
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'authenticationRequestId' in response_body:
            self.__authentication_request_id = response_body['authenticationRequestId']
        if 'userLoginId' in response_body:
            self.__user_login_id = response_body['userLoginId']
        if 'agent' in response_body:
            self.__agent = AgenticAgentInfo()
            self.__agent.parse_rsp_body(response_body['agent'])
        if 'bindOnAuthorize' in response_body:
            self.__bind_on_authorize = response_body['bindOnAuthorize']
        if 'paymentMethod' in response_body:
            self.__payment_method = AgenticPaymentMethod()
            self.__payment_method.parse_rsp_body(response_body['paymentMethod'])
        if 'purchaseType' in response_body:
            self.__purchase_type = response_body['purchaseType']
        if 'mandate' in response_body:
            self.__mandate = AgenticMandate()
            self.__mandate.parse_rsp_body(response_body['mandate'])
        if 'redirectUrl' in response_body:
            self.__redirect_url = response_body['redirectUrl']
        if 'env' in response_body:
            self.__env = Env()
            self.__env.parse_rsp_body(response_body['env'])
        if 'userRegion' in response_body:
            self.__user_region = response_body['userRegion']
        if 'authenticationNotificationUrl' in response_body:
            self.__authentication_notification_url = response_body['authenticationNotificationUrl']
