import json
from com.alipay.ams.api.model.amount import Amount



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayTaxCreateTransactionRequest(AlipayRequest):
    def __init__(self):
        super(AlipayTaxCreateTransactionRequest, self).__init__("/ams/api/v1/tax/createTransaction") 

        self.__tax_calculation_id = None  # type: str
        self.__payment_reference = None  # type: str
        self.__paid_amount = None  # type: Amount
        self.__paid_time = None  # type: str
        self.__psp_name = None  # type: str, none_type
        

    @property
    def tax_calculation_id(self):
        """
        The owned original tax calculation ID. Reuse it when retrying this collection confirmation.
        """
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value
    @property
    def payment_reference(self):
        """
        The exact reference of the successful external PSP payment.
        """
        return self.__payment_reference

    @payment_reference.setter
    def payment_reference(self, value):
        self.__payment_reference = value
    @property
    def paid_amount(self):
        """Gets the paid_amount of this AlipayTaxCreateTransactionRequest.
        
        """
        return self.__paid_amount

    @paid_amount.setter
    def paid_amount(self, value):
        self.__paid_amount = value
    @property
    def paid_time(self):
        """
        The PSP payment completion time as an ISO 8601 date-time with Z or an explicit UTC offset (±HH:MM).
        """
        return self.__paid_time

    @paid_time.setter
    def paid_time(self, value):
        self.__paid_time = value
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
        if hasattr(self, "payment_reference") and self.payment_reference is not None:
            params['paymentReference'] = self.payment_reference
        if hasattr(self, "paid_amount") and self.paid_amount is not None:
            params['paidAmount'] = self.paid_amount
        if hasattr(self, "paid_time") and self.paid_time is not None:
            params['paidTime'] = self.paid_time
        if hasattr(self, "psp_name") and self.psp_name is not None:
            params['pspName'] = self.psp_name
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'taxCalculationId' in response_body:
            self.__tax_calculation_id = response_body['taxCalculationId']
        if 'paymentReference' in response_body:
            self.__payment_reference = response_body['paymentReference']
        if 'paidAmount' in response_body:
            self.__paid_amount = Amount()
            self.__paid_amount.parse_rsp_body(response_body['paidAmount'])
        if 'paidTime' in response_body:
            self.__paid_time = response_body['paidTime']
        if 'pspName' in response_body:
            self.__psp_name = response_body['pspName']
