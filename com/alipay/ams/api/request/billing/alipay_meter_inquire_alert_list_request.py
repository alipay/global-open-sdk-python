import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterInquireAlertListRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterInquireAlertListRequest, self).__init__("/ams/api/v1/meter/inquireAlertList") 

        self.__current_page = None  # type: int
        self.__page_size = None  # type: int
        self.__meter_id = None  # type: str
        self.__status = None  # type: str
        self.__alert_type = None  # type: str
        self.__last_triggered_start_time = None  # type: str
        self.__last_triggered_end_time = None  # type: str
        

    @property
    def current_page(self):
        """Gets the current_page of this AlipayMeterInquireAlertListRequest.
        
        """
        return self.__current_page

    @current_page.setter
    def current_page(self, value):
        self.__current_page = value
    @property
    def page_size(self):
        """Gets the page_size of this AlipayMeterInquireAlertListRequest.
        
        """
        return self.__page_size

    @page_size.setter
    def page_size(self, value):
        self.__page_size = value
    @property
    def meter_id(self):
        """Gets the meter_id of this AlipayMeterInquireAlertListRequest.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def status(self):
        """Gets the status of this AlipayMeterInquireAlertListRequest.
        
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value
    @property
    def alert_type(self):
        """Gets the alert_type of this AlipayMeterInquireAlertListRequest.
        
        """
        return self.__alert_type

    @alert_type.setter
    def alert_type(self, value):
        self.__alert_type = value
    @property
    def last_triggered_start_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__last_triggered_start_time

    @last_triggered_start_time.setter
    def last_triggered_start_time(self, value):
        self.__last_triggered_start_time = value
    @property
    def last_triggered_end_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__last_triggered_end_time

    @last_triggered_end_time.setter
    def last_triggered_end_time(self, value):
        self.__last_triggered_end_time = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "current_page") and self.current_page is not None:
            params['currentPage'] = self.current_page
        if hasattr(self, "page_size") and self.page_size is not None:
            params['pageSize'] = self.page_size
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        if hasattr(self, "alert_type") and self.alert_type is not None:
            params['alertType'] = self.alert_type
        if hasattr(self, "last_triggered_start_time") and self.last_triggered_start_time is not None:
            params['lastTriggeredStartTime'] = self.last_triggered_start_time
        if hasattr(self, "last_triggered_end_time") and self.last_triggered_end_time is not None:
            params['lastTriggeredEndTime'] = self.last_triggered_end_time
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'currentPage' in response_body:
            self.__current_page = response_body['currentPage']
        if 'pageSize' in response_body:
            self.__page_size = response_body['pageSize']
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'status' in response_body:
            self.__status = response_body['status']
        if 'alertType' in response_body:
            self.__alert_type = response_body['alertType']
        if 'lastTriggeredStartTime' in response_body:
            self.__last_triggered_start_time = response_body['lastTriggeredStartTime']
        if 'lastTriggeredEndTime' in response_body:
            self.__last_triggered_end_time = response_body['lastTriggeredEndTime']
