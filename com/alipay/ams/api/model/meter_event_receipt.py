import json




class MeterEventReceipt:
    def __init__(self):
        
        self.__meter_id = None  # type: str
        self.__event_name = None  # type: str
        self.__customer_id = None  # type: str
        self.__idempotency_key = None  # type: str
        self.__event_timestamp = None  # type: int
        

    @property
    def meter_id(self):
        """Gets the meter_id of this MeterEventReceipt.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def event_name(self):
        """Gets the event_name of this MeterEventReceipt.
        
        """
        return self.__event_name

    @event_name.setter
    def event_name(self, value):
        self.__event_name = value
    @property
    def customer_id(self):
        """Gets the customer_id of this MeterEventReceipt.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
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


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "event_name") and self.event_name is not None:
            params['eventName'] = self.event_name
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "idempotency_key") and self.idempotency_key is not None:
            params['idempotencyKey'] = self.idempotency_key
        if hasattr(self, "event_timestamp") and self.event_timestamp is not None:
            params['eventTimestamp'] = self.event_timestamp
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'eventName' in response_body:
            self.__event_name = response_body['eventName']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'idempotencyKey' in response_body:
            self.__idempotency_key = response_body['idempotencyKey']
        if 'eventTimestamp' in response_body:
            self.__event_timestamp = response_body['eventTimestamp']
