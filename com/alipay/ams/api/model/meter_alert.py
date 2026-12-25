import json




class MeterAlert:
    def __init__(self):
        
        self.__alert_id = None  # type: str
        self.__alert_name = None  # type: str
        self.__alert_type = None  # type: str
        self.__recurrence = None  # type: str
        self.__status = None  # type: str
        self.__meter_id = None  # type: str
        self.__meter_name = None  # type: str
        self.__threshold = None  # type: int
        self.__customer_scope = None  # type: str
        self.__customer_id = None  # type: str
        self.__customer_name = None  # type: str
        self.__last_trigger_time = None  # type: str
        self.__create_time = None  # type: str
        self.__update_time = None  # type: str
        

    @property
    def alert_id(self):
        """Gets the alert_id of this MeterAlert.
        
        """
        return self.__alert_id

    @alert_id.setter
    def alert_id(self, value):
        self.__alert_id = value
    @property
    def alert_name(self):
        """Gets the alert_name of this MeterAlert.
        
        """
        return self.__alert_name

    @alert_name.setter
    def alert_name(self, value):
        self.__alert_name = value
    @property
    def alert_type(self):
        """Gets the alert_type of this MeterAlert.
        
        """
        return self.__alert_type

    @alert_type.setter
    def alert_type(self, value):
        self.__alert_type = value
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
    def status(self):
        """Gets the status of this MeterAlert.
        
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value
    @property
    def meter_id(self):
        """Gets the meter_id of this MeterAlert.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def meter_name(self):
        """Gets the meter_name of this MeterAlert.
        
        """
        return self.__meter_name

    @meter_name.setter
    def meter_name(self, value):
        self.__meter_name = value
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
    def customer_scope(self):
        """Gets the customer_scope of this MeterAlert.
        
        """
        return self.__customer_scope

    @customer_scope.setter
    def customer_scope(self, value):
        self.__customer_scope = value
    @property
    def customer_id(self):
        """Gets the customer_id of this MeterAlert.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def customer_name(self):
        """Gets the customer_name of this MeterAlert.
        
        """
        return self.__customer_name

    @customer_name.setter
    def customer_name(self, value):
        self.__customer_name = value
    @property
    def last_trigger_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__last_trigger_time

    @last_trigger_time.setter
    def last_trigger_time(self, value):
        self.__last_trigger_time = value
    @property
    def create_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__create_time

    @create_time.setter
    def create_time(self, value):
        self.__create_time = value
    @property
    def update_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__update_time

    @update_time.setter
    def update_time(self, value):
        self.__update_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "alert_id") and self.alert_id is not None:
            params['alertId'] = self.alert_id
        if hasattr(self, "alert_name") and self.alert_name is not None:
            params['alertName'] = self.alert_name
        if hasattr(self, "alert_type") and self.alert_type is not None:
            params['alertType'] = self.alert_type
        if hasattr(self, "recurrence") and self.recurrence is not None:
            params['recurrence'] = self.recurrence
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "meter_name") and self.meter_name is not None:
            params['meterName'] = self.meter_name
        if hasattr(self, "threshold") and self.threshold is not None:
            params['threshold'] = self.threshold
        if hasattr(self, "customer_scope") and self.customer_scope is not None:
            params['customerScope'] = self.customer_scope
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "customer_name") and self.customer_name is not None:
            params['customerName'] = self.customer_name
        if hasattr(self, "last_trigger_time") and self.last_trigger_time is not None:
            params['lastTriggerTime'] = self.last_trigger_time
        if hasattr(self, "create_time") and self.create_time is not None:
            params['createTime'] = self.create_time
        if hasattr(self, "update_time") and self.update_time is not None:
            params['updateTime'] = self.update_time
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'alertId' in response_body:
            self.__alert_id = response_body['alertId']
        if 'alertName' in response_body:
            self.__alert_name = response_body['alertName']
        if 'alertType' in response_body:
            self.__alert_type = response_body['alertType']
        if 'recurrence' in response_body:
            self.__recurrence = response_body['recurrence']
        if 'status' in response_body:
            self.__status = response_body['status']
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'meterName' in response_body:
            self.__meter_name = response_body['meterName']
        if 'threshold' in response_body:
            self.__threshold = response_body['threshold']
        if 'customerScope' in response_body:
            self.__customer_scope = response_body['customerScope']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'customerName' in response_body:
            self.__customer_name = response_body['customerName']
        if 'lastTriggerTime' in response_body:
            self.__last_trigger_time = response_body['lastTriggerTime']
        if 'createTime' in response_body:
            self.__create_time = response_body['createTime']
        if 'updateTime' in response_body:
            self.__update_time = response_body['updateTime']
