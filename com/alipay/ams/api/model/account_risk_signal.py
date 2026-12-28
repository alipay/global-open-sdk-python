import json




class AccountRiskSignal:
    def __init__(self):
        
        self.__risk_type = None  # type: str
        self.__risk_score = None  # type: int
        self.__risk_level = None  # type: str
        

    @property
    def risk_type(self):
        """
        Risk category, such as MULTI_ACCOUNTING or ACCOUNT_SHARING. Maximum length: 32 characters.
        """
        return self.__risk_type

    @risk_type.setter
    def risk_type(self, value):
        self.__risk_type = value
    @property
    def risk_score(self):
        """
        Higher scores indicate higher risk. Range: 1 to 100.
        """
        return self.__risk_score

    @risk_score.setter
    def risk_score(self, value):
        self.__risk_score = value
    @property
    def risk_level(self):
        """
        Risk level, such as LOW, MEDIUM or HIGH. Maximum length: 16 characters.
        """
        return self.__risk_level

    @risk_level.setter
    def risk_level(self, value):
        self.__risk_level = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "risk_type") and self.risk_type is not None:
            params['riskType'] = self.risk_type
        if hasattr(self, "risk_score") and self.risk_score is not None:
            params['riskScore'] = self.risk_score
        if hasattr(self, "risk_level") and self.risk_level is not None:
            params['riskLevel'] = self.risk_level
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'riskType' in response_body:
            self.__risk_type = response_body['riskType']
        if 'riskScore' in response_body:
            self.__risk_score = response_body['riskScore']
        if 'riskLevel' in response_body:
            self.__risk_level = response_body['riskLevel']
