from com.alipay.ams.api.model.meter_alert_triggered_payload import MeterAlertTriggeredPayload


class MeterAlertTriggered(object):

    def __init__(self):
        self.__trigger_event_id = None  # type: str
        self.__alert_id = None  # type: str
        self.__title = None  # type: str
        self.__threshold = None  # type: int
        self.__trigger_time = None  # type: str
        self.__payload = None  # type: MeterAlertTriggeredPayload

    @property
    def trigger_event_id(self):
        """Identifier of this alert occurrence."""
        return self.__trigger_event_id

    @trigger_event_id.setter
    def trigger_event_id(self, value):
        self.__trigger_event_id = value

    @property
    def alert_id(self):
        """Identifier of the meter alert."""
        return self.__alert_id

    @alert_id.setter
    def alert_id(self, value):
        self.__alert_id = value

    @property
    def title(self):
        """Title of the meter alert."""
        return self.__title

    @title.setter
    def title(self, value):
        self.__title = value

    @property
    def threshold(self):
        """Threshold configured for the meter alert."""
        return self.__threshold

    @threshold.setter
    def threshold(self, value):
        self.__threshold = value

    @property
    def trigger_time(self):
        """ISO 8601 time when the alert triggered."""
        return self.__trigger_time

    @trigger_time.setter
    def trigger_time(self, value):
        self.__trigger_time = value

    @property
    def payload(self):
        """Customer and meter usage associated with this occurrence."""
        return self.__payload

    @payload.setter
    def payload(self, value):
        self.__payload = value

    def parse_rsp_body(self, body):
        if "triggerEventId" in body:
            self.trigger_event_id = body["triggerEventId"]
        if "alertId" in body:
            self.alert_id = body["alertId"]
        if "title" in body:
            self.title = body["title"]
        if "threshold" in body:
            self.threshold = body["threshold"]
        if "triggerTime" in body:
            self.trigger_time = body["triggerTime"]
        if "payload" in body:
            payload = None
            if body["payload"] is not None:
                payload = MeterAlertTriggeredPayload()
                payload.parse_rsp_body(body["payload"])
            self.payload = payload
