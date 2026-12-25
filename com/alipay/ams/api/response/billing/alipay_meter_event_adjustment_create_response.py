import json
from com.alipay.ams.api.model.result import Result
from com.alipay.ams.api.model.meter_event_cancel import MeterEventCancel
from com.alipay.ams.api.model.meter_adjustment_invoice_item import MeterAdjustmentInvoiceItem



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayMeterEventAdjustmentCreateResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__adjustment_id = None  # type: str
        self.__event_name = None  # type: str
        self.__customer_id = None  # type: str
        self.__type = None  # type: str
        self.__cancel = None  # type: MeterEventCancel
        self.__status = None  # type: str
        self.__created_time = None  # type: str
        self.__invoice_ids = None  # type: [str]
        self.__invoice_items = None  # type: [MeterAdjustmentInvoiceItem]
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def adjustment_id(self):
        """Gets the adjustment_id of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__adjustment_id

    @adjustment_id.setter
    def adjustment_id(self, value):
        self.__adjustment_id = value
    @property
    def event_name(self):
        """Gets the event_name of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__event_name

    @event_name.setter
    def event_name(self, value):
        self.__event_name = value
    @property
    def customer_id(self):
        """Gets the customer_id of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def type(self):
        """Gets the type of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value
    @property
    def cancel(self):
        """Gets the cancel of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__cancel

    @cancel.setter
    def cancel(self, value):
        self.__cancel = value
    @property
    def status(self):
        """
        PENDING means the cancellation was accepted; COMPLETE means summary correction finished.
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value
    @property
    def created_time(self):
        """
        ISO 8601 datetime string. Responses use UTC.
        """
        return self.__created_time

    @created_time.setter
    def created_time(self, value):
        self.__created_time = value
    @property
    def invoice_ids(self):
        """Gets the invoice_ids of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__invoice_ids

    @invoice_ids.setter
    def invoice_ids(self, value):
        self.__invoice_ids = value
    @property
    def invoice_items(self):
        """Gets the invoice_items of this AlipayMeterEventAdjustmentCreateResponse.
        
        """
        return self.__invoice_items

    @invoice_items.setter
    def invoice_items(self, value):
        self.__invoice_items = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "adjustment_id") and self.adjustment_id is not None:
            params['adjustmentId'] = self.adjustment_id
        if hasattr(self, "event_name") and self.event_name is not None:
            params['eventName'] = self.event_name
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "type") and self.type is not None:
            params['type'] = self.type
        if hasattr(self, "cancel") and self.cancel is not None:
            params['cancel'] = self.cancel
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        if hasattr(self, "created_time") and self.created_time is not None:
            params['createdTime'] = self.created_time
        if hasattr(self, "invoice_ids") and self.invoice_ids is not None:
            params['invoiceIds'] = self.invoice_ids
        if hasattr(self, "invoice_items") and self.invoice_items is not None:
            params['invoiceItems'] = self.invoice_items
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayMeterEventAdjustmentCreateResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'adjustmentId' in response_body:
            self.__adjustment_id = response_body['adjustmentId']
        if 'eventName' in response_body:
            self.__event_name = response_body['eventName']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'type' in response_body:
            self.__type = response_body['type']
        if 'cancel' in response_body:
            self.__cancel = MeterEventCancel()
            self.__cancel.parse_rsp_body(response_body['cancel'])
        if 'status' in response_body:
            self.__status = response_body['status']
        if 'createdTime' in response_body:
            self.__created_time = response_body['createdTime']
        if 'invoiceIds' in response_body:
            self.__invoice_ids = response_body['invoiceIds']
        if 'invoiceItems' in response_body:
            self.__invoice_items = []
            for item in response_body['invoiceItems']:
                obj = MeterAdjustmentInvoiceItem()
                obj.parse_rsp_body(item)
                self.__invoice_items.append(obj)
