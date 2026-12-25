class MeterAlertTriggeredPayload(object):

    def __init__(self):
        self.__customer_id = None  # type: str
        self.__meter_id = None  # type: str
        self.__value = None  # type: str

    @property
    def customer_id(self):
        """Identifier of the customer whose usage triggered the alert."""
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value

    @property
    def meter_id(self):
        """Identifier of the meter tracking usage."""
        return self.__meter_id

    @meter_id.setter
    def meter_id(self, value):
        self.__meter_id = value

    @property
    def value(self):
        """Metered usage reported with the alert."""
        return self.__value

    @value.setter
    def value(self, value):
        self.__value = value

    def parse_rsp_body(self, body):
        if "customerId" in body:
            self.customer_id = body["customerId"]
        if "meterId" in body:
            self.meter_id = body["meterId"]
        if "value" in body:
            self.value = body["value"]
