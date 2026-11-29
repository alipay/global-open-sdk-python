from com.alipay.ams.api.request.notify.alipay_notify import AlipayNotify
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.credit_note_notification_info import CreditNoteNotificationInfo
from com.alipay.ams.api.model.notify_invoice_info import NotifyInvoiceInfo


class AlipayCreditNoteResultNotify(AlipayNotify):
    """CREDIT_NOTE_RESULT payload. Delivery notify_id belongs to the outer envelope."""

    def __init__(self, notify_body):
        super(AlipayCreditNoteResultNotify, self).__init__()
        self.__credit_note_request_id = None  # type: str
        self.__credit_note_notification_type = None  # type: str
        self.__customer_id = None  # type: str
        self.__credit_note = None  # type: CreditNoteNotificationInfo
        self.__invoice = None  # type: NotifyInvoiceInfo
        self.__parse_notify_body(notify_body)

    @property
    def credit_note_request_id(self):
        """Merchant credit note creation request ID shared by all events for a credit note. Deduplicate deliveries using outer notify_id."""
        return self.__credit_note_request_id

    @credit_note_request_id.setter
    def credit_note_request_id(self, value):
        self.__credit_note_request_id = value

    @property
    def credit_note_notification_type(self):
        """Lifecycle event: CREATED, VOIDED, REFUND_SUCCEEDED, or REFUND_FAILED."""
        return self.__credit_note_notification_type

    @credit_note_notification_type.setter
    def credit_note_notification_type(self, value):
        self.__credit_note_notification_type = value

    @property
    def customer_id(self):
        """Customer ID associated with the credit note."""
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value

    @property
    def credit_note(self):
        """Credit note notification projection. Detail-only merchant metadata is not included."""
        return self.__credit_note

    @credit_note.setter
    def credit_note(self, value):
        self.__credit_note = value

    @property
    def invoice(self):
        """Associated invoice context and cumulative credit note amounts, captured at the event time."""
        return self.__invoice

    @invoice.setter
    def invoice(self, value):
        self.__invoice = value

    def __parse_notify_body(self, notify_body):
        notify = super(AlipayCreditNoteResultNotify, self).parse_notify_body(notify_body)
        if "creditNoteRequestId" in notify:
            self.__credit_note_request_id = notify["creditNoteRequestId"]
        if "creditNoteNotificationType" in notify:
            self.__credit_note_notification_type = notify["creditNoteNotificationType"]
        if "customerId" in notify:
            self.__customer_id = notify["customerId"]
        if "creditNote" in notify and notify["creditNote"] is not None:
            self.__credit_note = CreditNoteNotificationInfo()
            self.__credit_note.parse_rsp_body(notify["creditNote"])
        if "invoice" in notify and notify["invoice"] is not None:
            self.__invoice = NotifyInvoiceInfo()
            invoice = notify["invoice"]
            if "invoiceId" in invoice:
                self.__invoice.invoice_id = invoice["invoiceId"]
            if "invoiceStatus" in invoice:
                self.__invoice.invoice_status = invoice["invoiceStatus"]
            if "originalAmount" in invoice and invoice["originalAmount"] is not None:
                self.__invoice.original_amount = Amount()
                self.__invoice.original_amount.parse_rsp_body(invoice["originalAmount"])
            if "prePaymentCreditNotesAmount" in invoice and invoice["prePaymentCreditNotesAmount"] is not None:
                self.__invoice.pre_payment_credit_notes_amount = Amount()
                self.__invoice.pre_payment_credit_notes_amount.parse_rsp_body(invoice["prePaymentCreditNotesAmount"])
            if "postPaymentCreditNotesAmount" in invoice and invoice["postPaymentCreditNotesAmount"] is not None:
                self.__invoice.post_payment_credit_notes_amount = Amount()
                self.__invoice.post_payment_credit_notes_amount.parse_rsp_body(invoice["postPaymentCreditNotesAmount"])
            if "adjustedAmount" in invoice and invoice["adjustedAmount"] is not None:
                self.__invoice.adjusted_amount = Amount()
                self.__invoice.adjusted_amount.parse_rsp_body(invoice["adjustedAmount"])

