import json




class MeterAdjustmentInvoiceItem:
    def __init__(self):
        
        self.__invoice_id = None  # type: str
        self.__meter_id = None  # type: str
        

    @property
    def invoice_id(self):
        """Gets the invoice_id of this MeterAdjustmentInvoiceItem.
        
        """
        return self.__invoice_id

    @invoice_id.setter
    def invoice_id(self, value):
        self.__invoice_id = value
    @property
    def meter_id(self):
        """Gets the meter_id of this MeterAdjustmentInvoiceItem.
        
        """
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "invoice_id") and self.invoice_id is not None:
            params['invoiceId'] = self.invoice_id
        if hasattr(self, "meter_id") and self.meter_id is not None:
            params['meterId'] = self.meter_id
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'invoiceId' in response_body:
            self.__invoice_id = response_body['invoiceId']
        if 'meterId' in response_body:
            self.__meter_id = response_body['meterId']
