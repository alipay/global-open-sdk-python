import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_alert import MeterAlert



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterCreateAlertResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__alert_id = None  # type: str
        self.__alert = None  # type: MeterAlert
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterCreateAlertResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def alert_id(self):
        """Gets the alert_id of this AlipayMeterCreateAlertResponse.
        
        """
        return self.__alert_id

    @alert_id.setter
    def alert_id(self, value):
        self.__alert_id = value
    @property
    def alert(self):
        """Gets the alert of this AlipayMeterCreateAlertResponse.
        
        """
        return self.__alert

    @alert.setter
    def alert(self, value):
        self.__alert = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "alert_id") and self.alert_id is not None:
            params['alertId'] = self.alert_id
        if hasattr(self, "alert") and self.alert is not None:
            params['alert'] = self.alert
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterCreateAlertResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'alertId' in response_body:
            self.__alert_id = response_body['alertId']
        if 'alert' in response_body:
            self.__alert = MeterAlert()
            self.__alert.parse_rsp_body(response_body['alert'])
