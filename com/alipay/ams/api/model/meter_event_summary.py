import json




class MeterEventSummary:
    def __init__(self):
        
        self.__summary_id = None  # type: str
        self.__meter_id = None  # type: str
        self.__aggregated_value = None  # type: str
        self.__start_date_time = None  # type: str
        self.__end_date_time = None  # type: str
        

    @property
    def summary_id(self):
        """Gets the summary_id of this MeterEventSummary.
        
        """
        return self.__summary_id

    @summary_id.setter
    def summary_id(self, value):
        self.__summary_id = value
    @property
    def meter_id(self):
        """Gets the meter_id of this MeterEventSummary.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value
    @property
    def aggregated_value(self):
        """
        Aggregated usage represented as a decimal string.
        """
        return self.__aggregated_value

    @aggregated_value.setter
    def aggregated_value(self, value):
        self.__aggregated_value = value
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


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "summary_id") and self.summary_id is not None:
            params['summaryId'] = self.summary_id
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        if hasattr(self, "aggregated_value") and self.aggregated_value is not None:
            params['aggregatedValue'] = self.aggregated_value
        if hasattr(self, "start_date_time") and self.start_date_time is not None:
            params['startDateTime'] = self.start_date_time
        if hasattr(self, "end_date_time") and self.end_date_time is not None:
            params['endDateTime'] = self.end_date_time
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'summaryId' in response_body:
            self.__summary_id = response_body['summaryId']
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
        if 'aggregatedValue' in response_body:
            self.__aggregated_value = response_body['aggregatedValue']
        if 'startDateTime' in response_body:
            self.__start_date_time = response_body['startDateTime']
        if 'endDateTime' in response_body:
            self.__end_date_time = response_body['endDateTime']
