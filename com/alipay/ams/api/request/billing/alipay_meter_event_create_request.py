import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterEventCreateRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterEventCreateRequest, self).__init__("/ams/api/v1/meter/event/create") 

        self.__event_name = None  # type: str
        self.__usage_scenario = None  # type: str
        self.__idempotency_key = None  # type: str
        self.__event_timestamp = None  # type: int
        self.__payload = None  # type: {str: (str,)}
        

    @property
    def event_name(self):
        """Gets the event_name of this AlipayMeterEventCreateRequest.
        
        """
        return self.__event_name

    @event_name.setter
    def event_name(self, value):
        self.__event_name = value
    @property
    def usage_scenario(self):
        """
        Send SUBSCRIPTION. Omission is temporarily supported; explicit null or blank values are invalid.
        """
        return self.__usage_scenario

    @usage_scenario.setter
    def usage_scenario(self, value):
        self.__usage_scenario = value
    @property
    def idempotency_key(self):
        """
        Original event key for cancellation; preserve the event key across retries.
        """
        return self.__idempotency_key

    @idempotency_key.setter
    def idempotency_key(self, value):
        self.__idempotency_key = value
    @property
    def event_timestamp(self):
        """
        Unix milliseconds. Omission or null uses receipt time. Preserve the original time when retrying.
        """
        return self.__event_timestamp

    @event_timestamp.setter
    def event_timestamp(self, value):
        self.__event_timestamp = value
    @property
    def payload(self):
        """
        String values keyed by customerId, the configured usage value key and optional custom keys.
        """
        return self.__payload

    @payload.setter
    def payload(self, value):
        self.__payload = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "event_name") and self.event_name is not None:
            params['eventName'] = self.event_name
        if hasattr(self, "usage_scenario") and self.usage_scenario is not None:
            params['usageScenario'] = self.usage_scenario
        if hasattr(self, "idempotency_key") and self.idempotency_key is not None:
            params['idempotencyKey'] = self.idempotency_key
        if hasattr(self, "event_timestamp") and self.event_timestamp is not None:
            params['eventTimestamp'] = self.event_timestamp
        if hasattr(self, "payload") and self.payload is not None:
            params['payload'] = self.payload
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'eventName' in response_body:
            self.__event_name = response_body['eventName']
        if 'usageScenario' in response_body:
            self.__usage_scenario = response_body['usageScenario']
        if 'idempotencyKey' in response_body:
            self.__idempotency_key = response_body['idempotencyKey']
        if 'eventTimestamp' in response_body:
            self.__event_timestamp = response_body['eventTimestamp']
        if 'payload' in response_body:
            self.__payload = response_body['payload']
