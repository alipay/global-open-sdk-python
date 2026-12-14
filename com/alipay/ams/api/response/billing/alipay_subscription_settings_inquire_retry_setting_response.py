import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.subscription_retry_config import SubscriptionRetryConfig



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipaySubscriptionSettingsInquireRetrySettingResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__settings = None  # type: SubscriptionRetryConfig
        self.__update_time = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipaySubscriptionSettingsInquireRetrySettingResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def settings(self):
        """Gets the settings of this AlipaySubscriptionSettingsInquireRetrySettingResponse.
        
        """
        return self.__settings

    @settings.setter
    def settings(self, value):
        self.__settings = value
    @property
    def update_time(self):
        """
        Latest saved-policy time as ISO 8601 seconds with a numeric offset. Present on success; absent on F or U. A repeated save refreshes this time.
        """
        return self.__update_time

    @update_time.setter
    def update_time(self, value):
        self.__update_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "settings") and self.settings is not None:
            params['settings'] = self.settings
        if hasattr(self, "update_time") and self.update_time is not None:
            params['updateTime'] = self.update_time
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipaySubscriptionSettingsInquireRetrySettingResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'settings' in response_body:
            self.__settings = SubscriptionRetryConfig()
            self.__settings.parse_rsp_body(response_body['settings'])
        if 'updateTime' in response_body:
            self.__update_time = response_body['updateTime']
