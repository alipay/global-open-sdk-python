import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_event_receipt import MeterEventReceipt



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterEventCreateResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__meter_event = None  # type: MeterEventReceipt
        self.__retry_after = None  # type: int
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterEventCreateResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def meter_event(self):
        """Gets the meter_event of this AlipayMeterEventCreateResponse.
        
        """
        return self.__meter_event

    @meter_event.setter
    def meter_event(self, value):
        self.__meter_event = value
    @property
    def retry_after(self):
        """
        Minimum wait in milliseconds before retrying a throttled request.
        """
        return self.__retry_after

    @retry_after.setter
    def retry_after(self, value):
        self.__retry_after = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "meter_event") and self.meter_event is not None:
            params['meterEvent'] = self.meter_event
        if hasattr(self, "retry_after") and self.retry_after is not None:
            params['retryAfter'] = self.retry_after
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterEventCreateResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'meterEvent' in response_body:
            self.__meter_event = MeterEventReceipt()
            self.__meter_event.parse_rsp_body(response_body['meterEvent'])
        if 'retryAfter' in response_body:
            self.__retry_after = response_body['retryAfter']
