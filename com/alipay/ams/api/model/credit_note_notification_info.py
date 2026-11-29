import json

from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.credit_note_notification_item import CreditNoteNotificationItem


class CreditNoteNotificationInfo:
    """Current credit note notification projection."""

    def __init__(self):
        self.__credit_note_id = None  # type: str
        self.__type = None  # type: str
        self.__status = None  # type: str
        self.__total_amount = None  # type: Amount
        self.__refund_amount = None  # type: Amount
        self.__refund_status = None  # type: str
        self.__refund_id = None  # type: str
        self.__refund_destination = None  # type: str
        self.__reason = None  # type: str
        self.__reason_description = None  # type: str
        self.__memo = None  # type: str
        self.__effective_date = None  # type: str
        self.__issued_at = None  # type: str
        self.__refunded_at = None  # type: str
        self.__voided_at = None  # type: str
        self.__created_at = None  # type: str
        self.__items = None  # type: [CreditNoteNotificationItem]

    @property
    def credit_note_id(self):
        """Antom credit note identifier."""
        return self.__credit_note_id

    @credit_note_id.setter
    def credit_note_id(self, value):
        self.__credit_note_id = value

    @property
    def type(self):
        """Credit note type: PRE_PAYMENT against an OPEN invoice, or POST_PAYMENT against a PAID invoice."""
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value

    @property
    def status(self):
        """Credit note state: ISSUED, PROCESSING, REFUNDED, REFUND_FAILED, or VOIDED."""
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value

    @property
    def total_amount(self):
        """Total credit amount in minor currency units."""
        return self.__total_amount

    @total_amount.setter
    def total_amount(self, value):
        self.__total_amount = value

    @property
    def refund_amount(self):
        """Saved planned original-method refund for refund-bearing POST_PAYMENT; absent/null for note-only POST_PAYMENT and PRE_PAYMENT. This amount does not prove completion."""
        return self.__refund_amount

    @refund_amount.setter
    def refund_amount(self, value):
        self.__refund_amount = value

    @property
    def refund_status(self):
        """Saved refund progress: REFUND_INITIATED, REFUND_SUCCEEDED, or REFUND_FAILED. Absent/null before progress or for note-only notes; PRE_PAYMENT uses NOT_APPLICABLE where represented."""
        return self.__refund_status

    @refund_status.setter
    def refund_status(self, value):
        self.__refund_status = value

    @property
    def refund_id(self):
        """Saved payment-system refund reference when obtained; absent/null beforehand, for note-only POST_PAYMENT and PRE_PAYMENT. A reference alone does not prove success."""
        return self.__refund_id

    @refund_id.setter
    def refund_id(self, value):
        self.__refund_id = value

    @property
    def refund_destination(self):
        """Original-method refund routing REFUND. Present when provided at creation; otherwise absent/null."""
        return self.__refund_destination

    @refund_destination.setter
    def refund_destination(self, value):
        self.__refund_destination = value

    @property
    def reason(self):
        """Structured reason: DUPLICATE, FRAUDULENT, ORDER_CHANGE, PRODUCT_UNSATISFACTORY, PRICE_ADJUSTMENT, or OTHER."""
        return self.__reason

    @reason.setter
    def reason(self, value):
        self.__reason = value

    @property
    def reason_description(self):
        """Merchant-authored free-text reason; may contain merchant-controlled PII."""
        return self.__reason_description

    @reason_description.setter
    def reason_description(self, value):
        self.__reason_description = value

    @property
    def memo(self):
        """Merchant-authored customer-visible credit note PDF note; may contain merchant-controlled PII."""
        return self.__memo

    @memo.setter
    def memo(self, value):
        self.__memo = value

    @property
    def effective_date(self):
        """Effective date as ISO 8601 UTC midnight text."""
        return self.__effective_date

    @effective_date.setter
    def effective_date(self, value):
        self.__effective_date = value

    @property
    def issued_at(self):
        """ISO 8601 timestamp when the credit note was issued."""
        return self.__issued_at

    @issued_at.setter
    def issued_at(self, value):
        self.__issued_at = value

    @property
    def refunded_at(self):
        """ISO 8601 timestamp when refund was confirmed, present when status is REFUNDED."""
        return self.__refunded_at

    @refunded_at.setter
    def refunded_at(self, value):
        self.__refunded_at = value

    @property
    def voided_at(self):
        """ISO 8601 timestamp when voided, present when status is VOIDED."""
        return self.__voided_at

    @voided_at.setter
    def voided_at(self, value):
        self.__voided_at = value

    @property
    def created_at(self):
        """ISO 8601 creation timestamp shared by all events for a credit note. Order lifecycle events using outer notify_time."""
        return self.__created_at

    @created_at.setter
    def created_at(self, value):
        self.__created_at = value

    @property
    def items(self):
        """Credit note line items; [] when none, maximum 100."""
        return self.__items

    @items.setter
    def items(self, value):
        self.__items = value

    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str):
            response_body = json.loads(response_body)
        if "creditNoteId" in response_body:
            self.__credit_note_id = response_body["creditNoteId"]
        if "type" in response_body:
            self.__type = response_body["type"]
        if "status" in response_body:
            self.__status = response_body["status"]
        if "totalAmount" in response_body:
            if response_body["totalAmount"] is None:
                self.__total_amount = None
            else:
                self.__total_amount = Amount()
                self.__total_amount.parse_rsp_body(response_body["totalAmount"])
        if "refundAmount" in response_body:
            if response_body["refundAmount"] is None:
                self.__refund_amount = None
            else:
                self.__refund_amount = Amount()
                self.__refund_amount.parse_rsp_body(response_body["refundAmount"])
        if "refundStatus" in response_body:
            self.__refund_status = response_body["refundStatus"]
        if "refundId" in response_body:
            self.__refund_id = response_body["refundId"]
        if "refundDestination" in response_body:
            self.__refund_destination = response_body["refundDestination"]
        if "reason" in response_body:
            self.__reason = response_body["reason"]
        if "reasonDescription" in response_body:
            self.__reason_description = response_body["reasonDescription"]
        if "memo" in response_body:
            self.__memo = response_body["memo"]
        if "effectiveDate" in response_body:
            self.__effective_date = response_body["effectiveDate"]
        if "issuedAt" in response_body:
            self.__issued_at = response_body["issuedAt"]
        if "refundedAt" in response_body:
            self.__refunded_at = response_body["refundedAt"]
        if "voidedAt" in response_body:
            self.__voided_at = response_body["voidedAt"]
        if "createdAt" in response_body:
            self.__created_at = response_body["createdAt"]
        if "items" in response_body:
            if response_body["items"] is None:
                self.__items = None
            else:
                self.__items = []
                for item_body in response_body["items"]:
                    item = CreditNoteNotificationItem()
                    item.parse_rsp_body(item_body)
                    self.__items.append(item)

