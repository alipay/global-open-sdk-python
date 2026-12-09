import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.amount import Amount



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayTaxReverseTransactionResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__tax_calculation_id = None  # type: str
        self.__refund_request_id = None  # type: str
        self.__refund_confirmation_id = None  # type: str
        self.__refunded_amount = None  # type: Amount
        self.__refunded_tax_amount = None  # type: Amount
        self.__confirmed_time = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayTaxReverseTransactionResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def tax_calculation_id(self):
        """
        The saved original tax calculation ID. Returned only on success (S).
        """
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value
    @property
    def refund_request_id(self):
        """
        The saved merchant-supplied refund request ID. Returned only on success (S), including replay.
        """
        return self.__refund_request_id

    @refund_request_id.setter
    def refund_request_id(self, value):
        self.__refund_request_id = value
    @property
    def refund_confirmation_id(self):
        """
        The Antom ID of the recorded refund. Match it to taxTransactionId on a REVERSAL inquiry row. Returned only on success (S).
        """
        return self.__refund_confirmation_id

    @refund_confirmation_id.setter
    def refund_confirmation_id(self, value):
        self.__refund_confirmation_id = value
    @property
    def refunded_amount(self):
        """Gets the refunded_amount of this AlipayTaxReverseTransactionResponse.
        
        """
        return self.__refunded_amount

    @refunded_amount.setter
    def refunded_amount(self, value):
        self.__refunded_amount = value
    @property
    def refunded_tax_amount(self):
        """Gets the refunded_tax_amount of this AlipayTaxReverseTransactionResponse.
        
        """
        return self.__refunded_tax_amount

    @refunded_tax_amount.setter
    def refunded_tax_amount(self, value):
        self.__refunded_tax_amount = value
    @property
    def confirmed_time(self):
        """
        The saved Antom finalization time in UTC Z, with optional fractional seconds. Returned only on success (S) and unchanged on replay.
        """
        return self.__confirmed_time

    @confirmed_time.setter
    def confirmed_time(self, value):
        self.__confirmed_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "tax_calculation_id") and self.tax_calculation_id is not None:
            params['taxCalculationId'] = self.tax_calculation_id
        if hasattr(self, "refund_request_id") and self.refund_request_id is not None:
            params['refundRequestId'] = self.refund_request_id
        if hasattr(self, "refund_confirmation_id") and self.refund_confirmation_id is not None:
            params['refundConfirmationId'] = self.refund_confirmation_id
        if hasattr(self, "refunded_amount") and self.refunded_amount is not None:
            params['refundedAmount'] = self.refunded_amount
        if hasattr(self, "refunded_tax_amount") and self.refunded_tax_amount is not None:
            params['refundedTaxAmount'] = self.refunded_tax_amount
        if hasattr(self, "confirmed_time") and self.confirmed_time is not None:
            params['confirmedTime'] = self.confirmed_time
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayTaxReverseTransactionResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'taxCalculationId' in response_body:
            self.__tax_calculation_id = response_body['taxCalculationId']
        if 'refundRequestId' in response_body:
            self.__refund_request_id = response_body['refundRequestId']
        if 'refundConfirmationId' in response_body:
            self.__refund_confirmation_id = response_body['refundConfirmationId']
        if 'refundedAmount' in response_body:
            self.__refunded_amount = Amount()
            self.__refunded_amount.parse_rsp_body(response_body['refundedAmount'])
        if 'refundedTaxAmount' in response_body:
            self.__refunded_tax_amount = Amount()
            self.__refunded_tax_amount.parse_rsp_body(response_body['refundedTaxAmount'])
        if 'confirmedTime' in response_body:
            self.__confirmed_time = response_body['confirmedTime']
