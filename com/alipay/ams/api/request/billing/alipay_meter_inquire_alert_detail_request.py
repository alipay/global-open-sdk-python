import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterInquireAlertDetailRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterInquireAlertDetailRequest, self).__init__("/ams/api/v1/meter/inquireAlertDetail") 

        self.__alert_id = None  # type: str
        

    @property
    def alert_id(self):
        """Gets the alert_id of this AlipayMeterInquireAlertDetailRequest.
        
        """
        return self.__alert_id

    @alert_id.setter
    def alert_id(self, value):
        self.__alert_id = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "alert_id") and self.alert_id is not None:
            params['alertId'] = self.alert_id
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'alertId' in response_body:
            self.__alert_id = response_body['alertId']
