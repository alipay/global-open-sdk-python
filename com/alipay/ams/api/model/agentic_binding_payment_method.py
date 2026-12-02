import json




class AgenticBindingPaymentMethod:
    def __init__(self):
        
        self.__payment_method_type = None  # type: str
        self.__selected_card_brand = None  # type: str
        

    @property
    def payment_method_type(self):
        """
        Payment method type. Supported case-sensitive values are CARD, AlipayCN, AlipayHK, and MPay.
        """
        return self.__payment_method_type

    @payment_method_type.setter
    def payment_method_type(self, value):
        self.__payment_method_type = value
    @property
    def selected_card_brand(self):
        """
        Case-sensitive card brand. Supported card values are VISA and MASTERCARD. Omit for APM; see the operation for required combinations.
        """
        return self.__selected_card_brand

    @selected_card_brand.setter
    def selected_card_brand(self, value):
        self.__selected_card_brand = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "payment_method_type") and self.payment_method_type is not None:
            params['paymentMethodType'] = self.payment_method_type
        if hasattr(self, "selected_card_brand") and self.selected_card_brand is not None:
            params['selectedCardBrand'] = self.selected_card_brand
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'paymentMethodType' in response_body:
            self.__payment_method_type = response_body['paymentMethodType']
        if 'selectedCardBrand' in response_body:
            self.__selected_card_brand = response_body['selectedCardBrand']
