import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterEventSummaryInquireListRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterEventSummaryInquireListRequest, self).__init__("/ams/api/v1/meter/eventSummary/inquireList") 

        self.__meter_id = None  # type: str
        self.__customer_id = None  # type: str
        self.__start_date_time = None  # type: str
        self.__end_date_time = None  # type: str
        self.__value_grouping_window = None  # type: str
        self.__limit = None  # type: int
        self.__starting_after = None  # type: str
        self.__ending_before = None  # type: str
        

    @property
    def meter_id(self):
        """Gets the meter_id of this AlipayMeterEventSummaryInquireListRequest.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def customer_id(self):
        """Gets the customer_id of this AlipayMeterEventSummaryInquireListRequest.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def start_date_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__start_date_time

    @start_date_time.setter
    def start_date_time(self, value):
        self.__start_date_time = value
    @property
    def end_date_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__end_date_time

    @end_date_time.setter
    def end_date_time(self, value):
        self.__end_date_time = value
    @property
    def value_grouping_window(self):
        """Gets the value_grouping_window of this AlipayMeterEventSummaryInquireListRequest.
        
        """
        return self.__value_grouping_window

    @value_grouping_window.setter
    def value_grouping_window(self, value):
        self.__value_grouping_window = value
    @property
    def limit(self):
        """Gets the limit of this AlipayMeterEventSummaryInquireListRequest.
        
        """
        return self.__limit

    @limit.setter
    def limit(self, value):
        self.__limit = value
    @property
    def starting_after(self):
        """
        Forward cursor. Do not combine with endingBefore.
        """
        return self.__starting_after

    @starting_after.setter
    def starting_after(self, value):
        self.__starting_after = value
    @property
    def ending_before(self):
        """
        Backward cursor. Do not combine with startingAfter.
        """
        return self.__ending_before

    @ending_before.setter
    def ending_before(self, value):
        self.__ending_before = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "start_date_time") and self.start_date_time is not None:
            params['startDateTime'] = self.start_date_time
        if hasattr(self, "end_date_time") and self.end_date_time is not None:
            params['endDateTime'] = self.end_date_time
        if hasattr(self, "value_grouping_window") and self.value_grouping_window is not None:
            params['valueGroupingWindow'] = self.value_grouping_window
        if hasattr(self, "limit") and self.limit is not None:
            params['limit'] = self.limit
        if hasattr(self, "starting_after") and self.starting_after is not None:
            params['startingAfter'] = self.starting_after
        if hasattr(self, "ending_before") and self.ending_before is not None:
            params['endingBefore'] = self.ending_before
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'startDateTime' in response_body:
            self.__start_date_time = response_body['startDateTime']
        if 'endDateTime' in response_body:
            self.__end_date_time = response_body['endDateTime']
        if 'valueGroupingWindow' in response_body:
            self.__value_grouping_window = response_body['valueGroupingWindow']
        if 'limit' in response_body:
            self.__limit = response_body['limit']
        if 'startingAfter' in response_body:
            self.__starting_after = response_body['startingAfter']
        if 'endingBefore' in response_body:
            self.__ending_before = response_body['endingBefore']
