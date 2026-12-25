import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_alert import MeterAlert



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterInquireAlertDetailResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__alert = None  # type: MeterAlert
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterInquireAlertDetailResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def alert(self):
        """Gets the alert of this AlipayMeterInquireAlertDetailResponse.
        
        """
        return self.__alert

    @alert.setter
    def alert(self, value):
        self.__alert = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "alert") and self.alert is not None:
            params['alert'] = self.alert
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterInquireAlertDetailResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'alert' in response_body:
            self.__alert = MeterAlert()
            self.__alert.parse_rsp_body(response_body['alert'])
