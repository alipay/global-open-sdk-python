import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_alert import MeterAlert
from com.alipay.ams.api.model.meter_alert_paginator import MeterAlertPaginator



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterInquireAlertListResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__alerts = None  # type: [MeterAlert]
        self.__paginator = None  # type: MeterAlertPaginator
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterInquireAlertListResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def alerts(self):
        """Gets the alerts of this AlipayMeterInquireAlertListResponse.
        
        """
        return self.__alerts

    @alerts.setter
    def alerts(self, value):
        self.__alerts = value
    @property
    def paginator(self):
        """Gets the paginator of this AlipayMeterInquireAlertListResponse.
        
        """
        return self.__paginator

    @paginator.setter
    def paginator(self, value):
        self.__paginator = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "alerts") and self.alerts is not None:
            params['alerts'] = self.alerts
        if hasattr(self, "paginator") and self.paginator is not None:
            params['paginator'] = self.paginator
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterInquireAlertListResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'alerts' in response_body:
            self.__alerts = []
            for item in response_body['alerts']:
                obj = MeterAlert()
                obj.parse_rsp_body(item)
                self.__alerts.append(obj)
        if 'paginator' in response_body:
            self.__paginator = MeterAlertPaginator()
            self.__paginator.parse_rsp_body(response_body['paginator'])
