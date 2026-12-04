import json
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.amount import Amount




class CreditNoteCreateItem:
    def __init__(self):
        
        self.__type = None  # type: str
        self.__invoice_item_id = None  # type: str
        self.__description = None  # type: str
        self.__quantity = None  # type: int
        self.__unit_amount = None  # type: Amount
        self.__item_amount = None  # type: Amount
        

    @property
    def type(self):
        """
        INVOICE_LINE_ITEM or CUSTOM_LINE_ITEM for each provided line. Maximum length: 32 characters.
        """
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value
    @property
    def invoice_item_id(self):
        """
        Required for an invoice-linked line. Use an item on the specified invoice. Maximum length: 64 characters.
        """
        return self.__invoice_item_id

    @invoice_item_id.setter
    def invoice_item_id(self, value):
        self.__invoice_item_id = value
    @property
    def description(self):
        """
        Supply a nonempty business description for a custom line. Omit an unset optional description for an invoice line. Explicit JSON null is outside the v1 schema. Maximum length: 256 characters.
        """
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value
    @property
    def quantity(self):
        """
        Whole quantity 1–999. Invoice quantity mode requires it and uses the remaining eligible quantity. Custom unit pricing defaults to 1. Omit it in amount mode.
        """
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value
    @property
    def unit_amount(self):
        """Gets the unit_amount of this CreditNoteCreateItem.
        
        """
        return self.__unit_amount

    @unit_amount.setter
    def unit_amount(self, value):
        self.__unit_amount = value
    @property
    def item_amount(self):
        """Gets the item_amount of this CreditNoteCreateItem.
        
        """
        return self.__item_amount

    @item_amount.setter
    def item_amount(self, value):
        self.__item_amount = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "type") and self.type is not None:
            params['type'] = self.type
        if hasattr(self, "invoice_item_id") and self.invoice_item_id is not None:
            params['invoiceItemId'] = self.invoice_item_id
        if hasattr(self, "description") and self.description is not None:
            params['description'] = self.description
        if hasattr(self, "quantity") and self.quantity is not None:
            params['quantity'] = self.quantity
        if hasattr(self, "unit_amount") and self.unit_amount is not None:
            params['unitAmount'] = self.unit_amount
        if hasattr(self, "item_amount") and self.item_amount is not None:
            params['itemAmount'] = self.item_amount
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'type' in response_body:
            self.__type = response_body['type']
        if 'invoiceItemId' in response_body:
            self.__invoice_item_id = response_body['invoiceItemId']
        if 'description' in response_body:
            self.__description = response_body['description']
        if 'quantity' in response_body:
            self.__quantity = response_body['quantity']
        if 'unitAmount' in response_body:
            self.__unit_amount = Amount()
            self.__unit_amount.parse_rsp_body(response_body['unitAmount'])
        if 'itemAmount' in response_body:
            self.__item_amount = Amount()
            self.__item_amount.parse_rsp_body(response_body['itemAmount'])
