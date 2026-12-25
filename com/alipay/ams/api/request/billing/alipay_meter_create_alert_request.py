import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterCreateAlertRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterCreateAlertRequest, self).__init__("/ams/api/v1/meter/createAlert") 

        self.__alert_request_id = None  # type: str
        self.__alert_name = None  # type: str
        self.__meter_id = None  # type: str
        self.__threshold = None  # type: int
        self.__recurrence = None  # type: str
        self.__customer_scope = None  # type: str
        self.__customer_id = None  # type: str
        

    @property
    def alert_request_id(self):
        """Gets the alert_request_id of this AlipayMeterCreateAlertRequest.
        
        """
        return self.__alert_request_id

    @alert_request_id.setter
    def alert_request_id(self, value):
        self.__alert_request_id = value
    @property
    def alert_name(self):
        """Gets the alert_name of this AlipayMeterCreateAlertRequest.
        
        """
        return self.__alert_name

    @alert_name.setter
    def alert_name(self, value):
        self.__alert_name = value
    @property
    def meter_id(self):
        """Gets the meter_id of this AlipayMeterCreateAlertRequest.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def threshold(self):
        """
        Usage threshold as an unquoted 64-bit integer. Avoid rounding in clients with limited integer precision.
        """
        return self.__threshold

    @threshold.setter
    def threshold(self, value):
        self.__threshold = value
    @property
    def recurrence(self):
        """
        Only ONE_TIME_PER_CUSTOMER is supported.
        """
        return self.__recurrence

    @recurrence.setter
    def recurrence(self, value):
        self.__recurrence = value
    @property
    def customer_scope(self):
        """Gets the customer_scope of this AlipayMeterCreateAlertRequest.
        
        """
        return self.__customer_scope

    @customer_scope.setter
    def customer_scope(self, value):
        self.__customer_scope = value
    @property
    def customer_id(self):
        """Gets the customer_id of this AlipayMeterCreateAlertRequest.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "alert_request_id") and self.alert_request_id is not None:
            params['alertRequestId'] = self.alert_request_id
        if hasattr(self, "alert_name") and self.alert_name is not None:
            params['alertName'] = self.alert_name
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "threshold") and self.threshold is not None:
            params['threshold'] = self.threshold
        if hasattr(self, "recurrence") and self.recurrence is not None:
            params['recurrence'] = self.recurrence
        if hasattr(self, "customer_scope") and self.customer_scope is not None:
            params['customerScope'] = self.customer_scope
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'alertRequestId' in response_body:
            self.__alert_request_id = response_body['alertRequestId']
        if 'alertName' in response_body:
            self.__alert_name = response_body['alertName']
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'threshold' in response_body:
            self.__threshold = response_body['threshold']
        if 'recurrence' in response_body:
            self.__recurrence = response_body['recurrence']
        if 'customerScope' in response_body:
            self.__customer_scope = response_body['customerScope']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
