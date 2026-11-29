import json

from com.alipay.ams.api.model.amount import Amount


class CreditNoteNotificationItem:
    """Current credit note notification projection."""

    def __init__(self):
        self.__credit_note_item_id = None  # type: str
        self.__type = None  # type: str
        self.__invoice_item_id = None  # type: str
        self.__description = None  # type: str
        self.__quantity = None  # type: int
        self.__direction = None  # type: str
        self.__unit_amount = None  # type: Amount
        self.__item_amount = None  # type: Amount

    @property
    def credit_note_item_id(self):
        """Credit note item business identifier."""
        return self.__credit_note_item_id

    @credit_note_item_id.setter
    def credit_note_item_id(self, value):
        self.__credit_note_item_id = value

    @property
    def type(self):
        """Line item type: INVOICE_LINE_ITEM or CUSTOM_LINE_ITEM."""
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value

    @property
    def invoice_item_id(self):
        """Referenced invoice item ID, present only for INVOICE_LINE_ITEM."""
        return self.__invoice_item_id

    @invoice_item_id.setter
    def invoice_item_id(self, value):
        self.__invoice_item_id = value

    @property
    def description(self):
        """Line item description; required for CUSTOM_LINE_ITEM."""
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value

    @property
    def quantity(self):
        """Quantity credited, from 1 to 999; present only in quantity mode."""
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value

    @property
    def direction(self):
        """Money flow: C credits the customer; D debits the customer. Always populated; service defaults to C at creation. D itemAmount is subtracted from the credit total."""
        return self.__direction

    @direction.setter
    def direction(self, value):
        self.__direction = value

    @property
    def unit_amount(self):
        """Unit amount in quantity mode: system-resolved for INVOICE_LINE_ITEM, merchant-supplied for CUSTOM_LINE_ITEM."""
        return self.__unit_amount

    @unit_amount.setter
    def unit_amount(self, value):
        self.__unit_amount = value

    @property
    def item_amount(self):
        """Line item amount; quantity mode derives unitAmount times quantity. D items subtract this magnitude from the credit total."""
        return self.__item_amount

    @item_amount.setter
    def item_amount(self, value):
        self.__item_amount = value

    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str):
            response_body = json.loads(response_body)
        if "creditNoteItemId" in response_body:
            self.__credit_note_item_id = response_body["creditNoteItemId"]
        if "type" in response_body:
            self.__type = response_body["type"]
        if "invoiceItemId" in response_body:
            self.__invoice_item_id = response_body["invoiceItemId"]
        if "description" in response_body:
            self.__description = response_body["description"]
        if "quantity" in response_body:
            self.__quantity = response_body["quantity"]
        if "direction" in response_body:
            self.__direction = response_body["direction"]
        if "unitAmount" in response_body:
            if response_body["unitAmount"] is None:
                self.__unit_amount = None
            else:
                self.__unit_amount = Amount()
                self.__unit_amount.parse_rsp_body(response_body["unitAmount"])
        if "itemAmount" in response_body:
            if response_body["itemAmount"] is None:
                self.__item_amount = None
            else:
                self.__item_amount = Amount()
                self.__item_amount.parse_rsp_body(response_body["itemAmount"])

