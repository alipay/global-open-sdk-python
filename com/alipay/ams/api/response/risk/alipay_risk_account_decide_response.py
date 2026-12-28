import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.account_risk_signal import AccountRiskSignal



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayRiskAccountDecideResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__decision = None  # type: str
        self.__account_risk_signals = None  # type: [AccountRiskSignal]
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayRiskAccountDecideResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def decision(self):
        """
        Decision on success: ACCEPT, REJECT or REVIEW. Maximum length: 32 characters.
        """
        return self.__decision

    @decision.setter
    def decision(self, value):
        self.__decision = value
    @property
    def account_risk_signals(self):
        """
        Up to 8 account risk signals.
        """
        return self.__account_risk_signals

    @account_risk_signals.setter
    def account_risk_signals(self, value):
        self.__account_risk_signals = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "decision") and self.decision is not None:
            params['decision'] = self.decision
        if hasattr(self, "account_risk_signals") and self.account_risk_signals is not None:
            params['accountRiskSignals'] = self.account_risk_signals
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayRiskAccountDecideResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'decision' in response_body:
            self.__decision = response_body['decision']
        if 'accountRiskSignals' in response_body:
            self.__account_risk_signals = []
            for item in response_body['accountRiskSignals']:
                obj = AccountRiskSignal()
                obj.parse_rsp_body(item)
                self.__account_risk_signals.append(obj)
