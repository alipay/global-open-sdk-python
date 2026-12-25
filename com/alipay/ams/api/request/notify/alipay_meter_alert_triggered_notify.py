from com.alipay.ams.api.model.meter_alert_triggered import MeterAlertTriggered
from com.alipay.ams.api.request.notify.alipay_notify import AlipayNotify


class AlipayMeterAlertTriggeredNotify(AlipayNotify):

    def __init__(self, notify_body):
        super().__init__()
        self.__alert_triggered = None  # type: MeterAlertTriggered
        self.__parse_notify_body(notify_body)

    @property
    def alert_triggered(self):
        """Details of the meter alert that triggered this notification."""
        return self.__alert_triggered

    def __parse_notify_body(self, notify_body):
        notify = super().parse_notify_body(notify_body)
        if notify.get("alertTriggered") is not None:
            alert = MeterAlertTriggered()
            alert.parse_rsp_body(notify["alertTriggered"])
            self.__alert_triggered = alert
