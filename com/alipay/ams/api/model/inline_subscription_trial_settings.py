import json




class InlineSubscriptionTrialSettings:
    def __init__(self):
        
        self.__trial_period_days = None  # type: int, none_type
        self.__trial_end = None  # type: str, none_type
        

    @property
    def trial_period_days(self):
        """
        Relative trial duration, from 1 to 365 days. Supply exactly one of trialPeriodDays and trialEnd.
        """
        return self.__trial_period_days

    @trial_period_days.setter
    def trial_period_days(self, value):
        self.__trial_period_days = value
    @property
    def trial_end(self):
        """
        Absolute future trial end in ISO 8601 format with an offset. Supply exactly one trial option.
        """
        return self.__trial_end

    @trial_end.setter
    def trial_end(self, value):
        self.__trial_end = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "trial_period_days") and self.trial_period_days is not None:
            params['trialPeriodDays'] = self.trial_period_days
        if hasattr(self, "trial_end") and self.trial_end is not None:
            params['trialEnd'] = self.trial_end
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'trialPeriodDays' in response_body:
            self.__trial_period_days = response_body['trialPeriodDays']
        if 'trialEnd' in response_body:
            self.__trial_end = response_body['trialEnd']
