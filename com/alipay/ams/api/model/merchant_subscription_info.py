import json
from com.alipay.ams.api.model.period_rule import PeriodRule
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.amount import Amount




class MerchantSubscriptionInfo:
    def __init__(self):
        
        self.__period_rule = None  # type: PeriodRule
        self.__is_authorization_and_pay = None  # type: bool
        self.__single_amount = None  # type: Amount
        self.__total_amount = None  # type: Amount
        self.__total_payment_time = None  # type: int
        

    @property
    def period_rule(self):
        """Gets the period_rule of this MerchantSubscriptionInfo.
        
        """
        return self.__period_rule

    @period_rule.setter
    def period_rule(self, value):
        self.__period_rule = value
    @property
    def is_authorization_and_pay(self):
        """
        Set to true for AlipayCN authorization and payment. In this case, singleAmount, periodRule and agreementInfo.authState are required.
        """
        return self.__is_authorization_and_pay

    @is_authorization_and_pay.setter
    def is_authorization_and_pay(self, value):
        self.__is_authorization_and_pay = value
    @property
    def single_amount(self):
        """Gets the single_amount of this MerchantSubscriptionInfo.
        
        """
        return self.__single_amount

    @single_amount.setter
    def single_amount(self, value):
        self.__single_amount = value
    @property
    def total_amount(self):
        """Gets the total_amount of this MerchantSubscriptionInfo.
        
        """
        return self.__total_amount

    @total_amount.setter
    def total_amount(self, value):
        self.__total_amount = value
    @property
    def total_payment_time(self):
        """
        Maximum number of payments under the agreement. Omit for no limit.
        """
        return self.__total_payment_time

    @total_payment_time.setter
    def total_payment_time(self, value):
        self.__total_payment_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "period_rule") and self.period_rule is not None:
            params['periodRule'] = self.period_rule
        if hasattr(self, "is_authorization_and_pay") and self.is_authorization_and_pay is not None:
            params['isAuthorizationAndPay'] = self.is_authorization_and_pay
        if hasattr(self, "single_amount") and self.single_amount is not None:
            params['singleAmount'] = self.single_amount
        if hasattr(self, "total_amount") and self.total_amount is not None:
            params['totalAmount'] = self.total_amount
        if hasattr(self, "total_payment_time") and self.total_payment_time is not None:
            params['totalPaymentTime'] = self.total_payment_time
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'periodRule' in response_body:
            self.__period_rule = PeriodRule()
            self.__period_rule.parse_rsp_body(response_body['periodRule'])
        if 'isAuthorizationAndPay' in response_body:
            self.__is_authorization_and_pay = response_body['isAuthorizationAndPay']
        if 'singleAmount' in response_body:
            self.__single_amount = Amount()
            self.__single_amount.parse_rsp_body(response_body['singleAmount'])
        if 'totalAmount' in response_body:
            self.__total_amount = Amount()
            self.__total_amount.parse_rsp_body(response_body['totalAmount'])
        if 'totalPaymentTime' in response_body:
            self.__total_payment_time = response_body['totalPaymentTime']
