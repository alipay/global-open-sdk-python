import json



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayInvoiceCreateViewLinkRequest(AlipayRequest):
    def __init__(self):
        super(AlipayInvoiceCreateViewLinkRequest, self).__init__("/ams/api/v1/billing/invoice/createViewLink") 

        self.__invoice_id = None  # type: str
        self.__invoice_request_id = None  # type: str
        self.__payment_id = None  # type: str
        self.__link_expiry_minutes = None  # type: int, none_type
        

    @property
    def invoice_id(self):
        """
        System-generated invoice ID returned at invoice creation time. Can be null if &#x60;invoiceRequestId&#x60; is provided. Format: alphanumeric with hyphens and underscores, max 64 characters (e.g., &#x60;inv_20260413_000123&#x60;).
        """
        return self.__invoice_id

    @invoice_id.setter
    def invoice_id(self, value):
        self.__invoice_id = value
    @property
    def invoice_request_id(self):
        """
        Merchant-supplied idempotency key used when the invoice was originally created. Can be null if &#x60;invoiceId&#x60; is provided. Maximum length: 64 characters.
        """
        return self.__invoice_request_id

    @invoice_request_id.setter
    def invoice_request_id(self, value):
        self.__invoice_request_id = value
    @property
    def payment_id(self):
        """
        The Antom payment ID for invoice lookup, up to 64 characters. Use it alone, without invoiceId or invoiceRequestId. Omission retains the existing invoice lookup rules.
        """
        return self.__payment_id

    @payment_id.setter
    def payment_id(self, value):
        self.__payment_id = value
    @property
    def link_expiry_minutes(self):
        """
        Maximum link lifetime from generation, in minutes (1-1440). Omission or JSON null uses 1440 minutes. Invoice expiry can shorten it; expiresAt reports the actual cutoff.
        """
        return self.__link_expiry_minutes

    @link_expiry_minutes.setter
    def link_expiry_minutes(self, value):
        self.__link_expiry_minutes = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "invoice_id") and self.invoice_id is not None:
            params['invoiceId'] = self.invoice_id
        if hasattr(self, "invoice_request_id") and self.invoice_request_id is not None:
            params['invoiceRequestId'] = self.invoice_request_id
        if hasattr(self, "payment_id") and self.payment_id is not None:
            params['paymentId'] = self.payment_id
        if hasattr(self, "link_expiry_minutes") and self.link_expiry_minutes is not None:
            params['linkExpiryMinutes'] = self.link_expiry_minutes
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'invoiceId' in response_body:
            self.__invoice_id = response_body['invoiceId']
        if 'invoiceRequestId' in response_body:
            self.__invoice_request_id = response_body['invoiceRequestId']
        if 'paymentId' in response_body:
            self.__payment_id = response_body['paymentId']
        if 'linkExpiryMinutes' in response_body:
            self.__link_expiry_minutes = response_body['linkExpiryMinutes']
