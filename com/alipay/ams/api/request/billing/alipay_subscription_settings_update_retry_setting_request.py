import json
from com.alipay.ams.api.model.subscription_retry_config import SubscriptionRetryConfig



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipaySubscriptionSettingsUpdateRetrySettingRequest(AlipayRequest):
    def __init__(self):
        super(AlipaySubscriptionSettingsUpdateRetrySettingRequest, self).__init__("/ams/api/v1/billing/subscriptionSettings/updateRetrySetting") 

        self.__settings = None  # type: SubscriptionRetryConfig
        

    @property
    def settings(self):
        """Gets the settings of this AlipaySubscriptionSettingsUpdateRetrySettingRequest.
        
        """
        return self.__settings

    @settings.setter
    def settings(self, value):
        self.__settings = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "settings") and self.settings is not None:
            params['settings'] = self.settings
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'settings' in response_body:
            self.__settings = SubscriptionRetryConfig()
            self.__settings.parse_rsp_body(response_body['settings'])
