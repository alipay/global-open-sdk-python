import json
from com.alipay.ams.api.model.meter_event_cancel import MeterEventCancel



from com.alipay.ams.api.request.alipay_request import AlipayRequest

class AlipayMeterEventAdjustmentCreateRequest(AlipayRequest):
    def __init__(self):
        super(AlipayMeterEventAdjustmentCreateRequest, self).__init__("/ams/api/v1/meter/eventAdjustment/create") 

        self.__request_id = None  # type: str
        self.__event_name = None  # type: str
        self.__customer_id = None  # type: str
        self.__type = None  # type: str
        self.__cancel = None  # type: MeterEventCancel
        

    @property
    def request_id(self):
        """
        Reuse this identifier and the identical request body to retrieve the adjustment status.
        """
        return self.__request_id

    @request_id.setter
    def request_id(self, value):
        self.__request_id = value
    @property
    def event_name(self):
        """Gets the event_name of this AlipayMeterEventAdjustmentCreateRequest.
        
        """
        return self.__event_name

    @event_name.setter
    def event_name(self, value):
        self.__event_name = value
    @property
    def customer_id(self):
        """Gets the customer_id of this AlipayMeterEventAdjustmentCreateRequest.
        
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def type(self):
        """Gets the type of this AlipayMeterEventAdjustmentCreateRequest.
        
        """
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value
    @property
    def cancel(self):
        """Gets the cancel of this AlipayMeterEventAdjustmentCreateRequest.
        
        """
        return self.__cancel

    @cancel.setter
    def cancel(self, value):
        self.__cancel = value


    def to_ams_json(self): 
        json_str = json.dumps(obj=self.to_ams_dict(), default=lambda o: o.to_ams_dict(), indent=3) 
        return json_str


    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "request_id") and self.request_id is not None:
            params['requestId'] = self.request_id
        if hasattr(self, "event_name") and self.event_name is not None:
            params['eventName'] = self.event_name
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "type") and self.type is not None:
            params['type'] = self.type
        if hasattr(self, "cancel") and self.cancel is not None:
            params['cancel'] = self.cancel
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'requestId' in response_body:
            self.__request_id = response_body['requestId']
        if 'eventName' in response_body:
            self.__event_name = response_body['eventName']
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'type' in response_body:
            self.__type = response_body['type']
        if 'cancel' in response_body:
            self.__cancel = MeterEventCancel()
            self.__cancel.parse_rsp_body(response_body['cancel'])
