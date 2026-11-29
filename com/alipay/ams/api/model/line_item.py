import json
from com.alipay.ams.api.model.amount import Amount
from com.alipay.ams.api.model.amount import Amount




class LineItem:
    def __init__(self):
        
        self.__credit_note_item_id = None  # type: str
        self.__type = None  # type: str
        self.__invoice_item_id = None  # type: str
        self.__description = None  # type: str
        self.__quantity = None  # type: str
        self.__direction = None  # type: str
        self.__unit_amount = None  # type: Amount
        self.__item_amount = None  # type: Amount
        self.__metadata = None  # type: {str: (str,)}
        

    @property
    def credit_note_item_id(self):
        """
        The credit note item id. Maximum length: 64 characters.
        """
        return self.__credit_note_item_id

    @credit_note_item_id.setter
    def credit_note_item_id(self, value):
        self.__credit_note_item_id = value
    @property
    def type(self):
        """
        The type. Maximum length: 32 characters.
        """
        return self.__type

    @type.setter
    def type(self, value):
        self.__type = value
    @property
    def invoice_item_id(self):
        """
        The invoice item id. Maximum length: 64 characters. Note: See documentation for details.
        """
        return self.__invoice_item_id

    @invoice_item_id.setter
    def invoice_item_id(self, value):
        self.__invoice_item_id = value
    @property
    def description(self):
        """
        The description. Maximum length: 256 characters.
        """
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value
    @property
    def quantity(self):
        """
        Quantity credited in quantity mode, from 1 to 999. Serialized as a JSON integer.
        """
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value
    @property
    def quantity_value(self):
        """Quantity as a native integer, or None when absent."""
        return self.__quantity_integer(self.__quantity)

    @quantity_value.setter
    def quantity_value(self, value):
        if value is not None and type(value) is not int:
            raise ValueError("Quantity must be an integer or None")
        self.__quantity = value

    @staticmethod
    def __quantity_integer(value):
        if value is None or type(value) is int:
            return value
        if isinstance(value, str):
            digits = value[1:] if value.startswith(("+", "-")) else value
            if digits and all(character in "0123456789" for character in digits):
                return int(value)
        raise ValueError("Quantity must be an integer or an integer string")

    @property
    def direction(self):
        """Money flow: C credits the customer; D debits and subtracts itemAmount from the credit total."""
        return self.__direction

    @direction.setter
    def direction(self, value):
        self.__direction = value

    @property
    def unit_amount(self):
        """Gets the unit_amount of this LineItem.
        
        """
        return self.__unit_amount

    @unit_amount.setter
    def unit_amount(self, value):
        self.__unit_amount = value
    @property
    def item_amount(self):
        """Gets the item_amount of this LineItem.
        
        """
        return self.__item_amount

    @item_amount.setter
    def item_amount(self, value):
        self.__item_amount = value
    @property
    def metadata(self):
        """
        Custom metadata for special use cases.
        """
        return self.__metadata

    @metadata.setter
    def metadata(self, value):
        self.__metadata = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "credit_note_item_id") and self.credit_note_item_id is not None:
            params['creditNoteItemId'] = self.credit_note_item_id
        if hasattr(self, "type") and self.type is not None:
            params['type'] = self.type
        if hasattr(self, "invoice_item_id") and self.invoice_item_id is not None:
            params['invoiceItemId'] = self.invoice_item_id
        if hasattr(self, "description") and self.description is not None:
            params['description'] = self.description
        if hasattr(self, "quantity") and self.quantity is not None:
            params['quantity'] = self.quantity_value
        if self.direction is not None:
            params['direction'] = self.direction
        if hasattr(self, "unit_amount") and self.unit_amount is not None:
            params['unitAmount'] = self.unit_amount
        if hasattr(self, "item_amount") and self.item_amount is not None:
            params['itemAmount'] = self.item_amount
        if hasattr(self, "metadata") and self.metadata is not None:
            params['metadata'] = self.metadata
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'creditNoteItemId' in response_body:
            self.__credit_note_item_id = response_body['creditNoteItemId']
        if 'type' in response_body:
            self.__type = response_body['type']
        if 'invoiceItemId' in response_body:
            self.__invoice_item_id = response_body['invoiceItemId']
        if 'description' in response_body:
            self.__description = response_body['description']
        if 'quantity' in response_body:
            self.__quantity_integer(response_body['quantity'])
            self.__quantity = response_body['quantity']
        if 'direction' in response_body:
            self.__direction = response_body['direction']
        if 'unitAmount' in response_body:
            self.__unit_amount = Amount()
            self.__unit_amount.parse_rsp_body(response_body['unitAmount'])
        if 'itemAmount' in response_body:
            self.__item_amount = Amount()
            self.__item_amount.parse_rsp_body(response_body['itemAmount'])
        if 'metadata' in response_body:
            self.__metadata = response_body['metadata']
