import json




class SubscriptionRetryGroup:
    def __init__(self):
        
        self.__enabled = None  # type: bool
        self.__intervals_days = None  # type: [int]
        

    @property
    def enabled(self):
        """
        Whether retries are enabled for this payment group. Send false to disable retries.
        """
        return self.__enabled

    @enabled.setter
    def enabled(self, value):
        self.__enabled = value
    @property
    def intervals_days(self):
        """
        Retry gaps in days. Enabled requires 1–10 values of 1–10 days, totaling at most 60. Disabled omission clears the schedule; a valid array retains it. Null and [] are invalid.
        """
        return self.__intervals_days

    @intervals_days.setter
    def intervals_days(self, value):
        self.__intervals_days = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "enabled") and self.enabled is not None:
            params['enabled'] = self.enabled
        if hasattr(self, "intervals_days") and self.intervals_days is not None:
            params['intervalsDays'] = self.intervals_days
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'enabled' in response_body:
            self.__enabled = response_body['enabled']
        if 'intervalsDays' in response_body:
            self.__intervals_days = response_body['intervalsDays']
