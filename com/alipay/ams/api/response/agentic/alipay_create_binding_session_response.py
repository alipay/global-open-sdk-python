import json
from com.alipay.ams.api.model.result import Result



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayCreateBindingSessionResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__normal_url = None  # type: str
        self.__binding_session_data = None  # type: str
        self.__binding_session_expiry_time = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayCreateBindingSessionResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def normal_url(self):
        """
        URL of the user session page. Returned when session creation succeeds. Maximum length: 2048 characters.
        """
        return self.__normal_url

    @normal_url.setter
    def normal_url(self, value):
        self.__normal_url = value
    @property
    def binding_session_data(self):
        """
        Encrypted frontend binding SDK data. Pass unchanged. Required only for S + CARD; omitted for APM and F/U. Valid until bindingSessionExpiryTime. Maximum length: 4096 characters.
        """
        return self.__binding_session_data

    @binding_session_data.setter
    def binding_session_data(self, value):
        self.__binding_session_data = value
    @property
    def binding_session_expiry_time(self):
        """
        Binding session expiration time as an ISO 8601 string with a timezone. Returned for S. After expiry, create a new session with a new bindingRequestId. Maximum length: 64 characters.
        """
        return self.__binding_session_expiry_time

    @binding_session_expiry_time.setter
    def binding_session_expiry_time(self, value):
        self.__binding_session_expiry_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "normal_url") and self.normal_url is not None:
            params['normalUrl'] = self.normal_url
        if hasattr(self, "binding_session_data") and self.binding_session_data is not None:
            params['bindingSessionData'] = self.binding_session_data
        if hasattr(self, "binding_session_expiry_time") and self.binding_session_expiry_time is not None:
            params['bindingSessionExpiryTime'] = self.binding_session_expiry_time
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayCreateBindingSessionResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'normalUrl' in response_body:
            self.__normal_url = response_body['normalUrl']
        if 'bindingSessionData' in response_body:
            self.__binding_session_data = response_body['bindingSessionData']
        if 'bindingSessionExpiryTime' in response_body:
            self.__binding_session_expiry_time = response_body['bindingSessionExpiryTime']
