import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_event_summary import MeterEventSummary



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterEventSummaryInquireListResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__has_more = None  # type: bool
        self.__meter_event_summaries = None  # type: [MeterEventSummary]
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterEventSummaryInquireListResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def has_more(self):
        """Gets the has_more of this AlipayMeterEventSummaryInquireListResponse.
        
        """
        return self.__has_more

    @has_more.setter
    def has_more(self, value):
        self.__has_more = value
    @property
    def meter_event_summaries(self):
        """Gets the meter_event_summaries of this AlipayMeterEventSummaryInquireListResponse.
        
        """
        return self.__meter_event_summaries

    @meter_event_summaries.setter
    def meter_event_summaries(self, value):
        self.__meter_event_summaries = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "has_more") and self.has_more is not None:
            params['hasMore'] = self.has_more
        if hasattr(self, "meter_event_summaries") and self.meter_event_summaries is not None:
            params['meterEventSummaries'] = self.meter_event_summaries
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterEventSummaryInquireListResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'hasMore' in response_body:
            self.__has_more = response_body['hasMore']
        if 'meterEventSummaries' in response_body:
            self.__meter_event_summaries = []
            for item in response_body['meterEventSummaries']:
                obj = MeterEventSummary()
                obj.parse_rsp_body(item)
                self.__meter_event_summaries.append(obj)
