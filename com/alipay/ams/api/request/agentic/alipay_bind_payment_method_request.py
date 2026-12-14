import json
from com.alipay.ams.api.model.agentic_agent_info import AgenticAgentInfo
from com.alipay.ams.api.model.env import Env
from com.alipay.ams.api.model.agentic_bind_payment_method import AgenticBindPaymentMethod



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayBindPaymentMethodRequest(AlipayRequest):
    def __init__(self):
        super(AlipayBindPaymentMethodRequest, self).__init__("/ams/api/v1/agenticPayment/bindPaymentMethod") 

        self.__binding_request_id = None  # type: str
        self.__user_login_id = None  # type: str
        self.__agent = None  # type: AgenticAgentInfo
        self.__user_region = None  # type: str
        self.__env = None  # type: Env
        self.__redirect_url = None  # type: str
        self.__binding_notification_url = None  # type: str
        self.__payment_method = None  # type: AgenticBindPaymentMethod
        

    @property
    def binding_request_id(self):
        """
        The binding correlation ID, not an idempotency key. Use a new ID for each new creation. For unknown results or timeouts, query the original operation before recreating. Maximum length: 64.
        """
        return self.__binding_request_id

    @binding_request_id.setter
    def binding_request_id(self, value):
        self.__binding_request_id = value
    @property
    def user_login_id(self):
        """
        The user email within this merchant. Required and nonempty. Reuse the exact value for subsequent queries and unbinding. Maximum length: 64.
        """
        return self.__user_login_id

    @user_login_id.setter
    def user_login_id(self, value):
        self.__user_login_id = value
    @property
    def agent(self):
        """Gets the agent of this AlipayBindPaymentMethodRequest.
        
        """
        return self.__agent

    @agent.setter
    def agent(self, value):
        self.__agent = value
    @property
    def user_region(self):
        """
        The ISO 3166-1 alpha-2 user region. Required for Visa, including token input without cardBrand. Confirm the token brand before binding. Length: 2.
        """
        return self.__user_region

    @user_region.setter
    def user_region(self, value):
        self.__user_region = value
    @property
    def env(self):
        """Gets the env of this AlipayBindPaymentMethodRequest.
        
        """
        return self.__env

    @env.setter
    def env(self, value):
        self.__env = value
    @property
    def redirect_url(self):
        """
        The return URL after binding. Supply it when automatic return to the merchant page is enabled; otherwise omit it. Maximum length: 2048.
        """
        return self.__redirect_url

    @redirect_url.setter
    def redirect_url(self, value):
        self.__redirect_url = value
    @property
    def binding_notification_url(self):
        """
        The merchant HTTPS URL for binding results. Supply the configured URL when notifications are enabled; otherwise use inquiry. Maximum length: 2048.
        """
        return self.__binding_notification_url

    @binding_notification_url.setter
    def binding_notification_url(self, value):
        self.__binding_notification_url = value
    @property
    def payment_method(self):
        """Gets the payment_method of this AlipayBindPaymentMethodRequest.
        
        """
        return self.__payment_method

    @payment_method.setter
    def payment_method(self, value):
        self.__payment_method = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "binding_request_id") and self.binding_request_id is not None:
            params['bindingRequestId'] = self.binding_request_id
        if hasattr(self, "user_login_id") and self.user_login_id is not None:
            params['userLoginId'] = self.user_login_id
        if hasattr(self, "agent") and self.agent is not None:
            params['agent'] = self.agent
        if hasattr(self, "user_region") and self.user_region is not None:
            params['userRegion'] = self.user_region
        if hasattr(self, "env") and self.env is not None:
            params['env'] = self.env
        if hasattr(self, "redirect_url") and self.redirect_url is not None:
            params['redirectUrl'] = self.redirect_url
        if hasattr(self, "binding_notification_url") and self.binding_notification_url is not None:
            params['bindingNotificationUrl'] = self.binding_notification_url
        if hasattr(self, "payment_method") and self.payment_method is not None:
            params['paymentMethod'] = self.payment_method
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'bindingRequestId' in response_body:
            self.__binding_request_id = response_body['bindingRequestId']
        if 'userLoginId' in response_body:
            self.__user_login_id = response_body['userLoginId']
        if 'agent' in response_body:
            self.__agent = AgenticAgentInfo()
            self.__agent.parse_rsp_body(response_body['agent'])
        if 'userRegion' in response_body:
            self.__user_region = response_body['userRegion']
        if 'env' in response_body:
            self.__env = Env()
            self.__env.parse_rsp_body(response_body['env'])
        if 'redirectUrl' in response_body:
            self.__redirect_url = response_body['redirectUrl']
        if 'bindingNotificationUrl' in response_body:
            self.__binding_notification_url = response_body['bindingNotificationUrl']
        if 'paymentMethod' in response_body:
            self.__payment_method = AgenticBindPaymentMethod()
            self.__payment_method.parse_rsp_body(response_body['paymentMethod'])
