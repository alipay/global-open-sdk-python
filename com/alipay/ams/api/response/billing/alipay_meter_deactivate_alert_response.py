import json
from com.alipay.ams.api.model.result import Result



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterDeactivateAlertResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__alert_id = None  # type: str
        self.__status = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterDeactivateAlertResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def alert_id(self):
        """Gets the alert_id of this AlipayMeterDeactivateAlertResponse.
        
        """
        return self.__alert_id

    @alert_id.setter
    def alert_id(self, value):
        self.__alert_id = value
    @property
    def status(self):
        """Gets the status of this AlipayMeterDeactivateAlertResponse.
        
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "alert_id") and self.alert_id is not None:
            params['alertId'] = self.alert_id
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterDeactivateAlertResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'alertId' in response_body:
            self.__alert_id = response_body['alertId']
        if 'status' in response_body:
            self.__status = response_body['status']
