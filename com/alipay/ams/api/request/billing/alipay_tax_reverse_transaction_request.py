import json
from com.alipay.ams.api.model.amount import Amount



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayTaxReverseTransactionRequest(AlipayRequest):
    def __init__(self):
        super(AlipayTaxReverseTransactionRequest, self).__init__("/ams/api/v1/tax/reverseTransaction") 

        self.__tax_calculation_id = None  # type: str
        self.__refund_request_id = None  # type: str
        self.__refund_reference = None  # type: str
        self.__refunded_amount = None  # type: Amount
        self.__refunded_time = None  # type: str
        self.__psp_name = None  # type: str, none_type
        

    @property
    def tax_calculation_id(self):
        """
        The original tax calculation ID used for the recorded collection.
        """
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value
    @property
    def refund_request_id(self):
        """
        The merchant-generated idempotency ID for one actual refund. Save it before the first request and reuse it for retries.
        """
        return self.__refund_request_id

    @refund_request_id.setter
    def refund_request_id(self, value):
        self.__refund_request_id = value
    @property
    def refund_reference(self):
        """
        The exact reference of the successful external PSP refund.
        """
        return self.__refund_reference

    @refund_reference.setter
    def refund_reference(self, value):
        self.__refund_reference = value
    @property
    def refunded_amount(self):
        """Gets the refunded_amount of this AlipayTaxReverseTransactionRequest.
        
        """
        return self.__refunded_amount

    @refunded_amount.setter
    def refunded_amount(self, value):
        self.__refunded_amount = value
    @property
    def refunded_time(self):
        """
        The PSP refund completion time as an ISO 8601 date-time with Z or an explicit UTC offset (±HH:MM).
        """
        return self.__refunded_time

    @refunded_time.setter
    def refunded_time(self, value):
        self.__refunded_time = value
    @property
    def psp_name(self):
        """
        The optional PSP display name. Omission, null, or an empty string is accepted. This value does not identify or route the event.
        """
        return self.__psp_name

    @psp_name.setter
    def psp_name(self, value):
        self.__psp_name = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "tax_calculation_id") and self.tax_calculation_id is not None:
            params['taxCalculationId'] = self.tax_calculation_id
        if hasattr(self, "refund_request_id") and self.refund_request_id is not None:
            params['refundRequestId'] = self.refund_request_id
        if hasattr(self, "refund_reference") and self.refund_reference is not None:
            params['refundReference'] = self.refund_reference
        if hasattr(self, "refunded_amount") and self.refunded_amount is not None:
            params['refundedAmount'] = self.refunded_amount
        if hasattr(self, "refunded_time") and self.refunded_time is not None:
            params['refundedTime'] = self.refunded_time
        if hasattr(self, "psp_name") and self.psp_name is not None:
            params['pspName'] = self.psp_name
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'taxCalculationId' in response_body:
            self.__tax_calculation_id = response_body['taxCalculationId']
        if 'refundRequestId' in response_body:
            self.__refund_request_id = response_body['refundRequestId']
        if 'refundReference' in response_body:
            self.__refund_reference = response_body['refundReference']
        if 'refundedAmount' in response_body:
            self.__refunded_amount = Amount()
            self.__refunded_amount.parse_rsp_body(response_body['refundedAmount'])
        if 'refundedTime' in response_body:
            self.__refunded_time = response_body['refundedTime']
        if 'pspName' in response_body:
            self.__psp_name = response_body['pspName']
