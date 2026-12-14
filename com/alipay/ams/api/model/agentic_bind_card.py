import json




class AgenticBindCard:
    def __init__(self):
        
        self.__card_no = None  # type: str
        self.__cvv = None  # type: str
        self.__expiry_month = None  # type: str
        self.__expiry_year = None  # type: str
        self.__card_brand = None  # type: str
        

    @property
    def card_no(self):
        """
        The plaintext card number. Required for plaintext card input and mutually exclusive with cardToken. Maximum length: 32.
        """
        return self.__card_no

    @card_no.setter
    def card_no(self, value):
        self.__card_no = value
    @property
    def cvv(self):
        """
        The card security code. Required for plaintext card input. Omit it when using cardToken. Maximum length: 3.
        """
        return self.__cvv

    @cvv.setter
    def cvv(self, value):
        self.__cvv = value
    @property
    def expiry_month(self):
        """
        The two-digit expiration month, from 01 to 12. Required for plaintext card input. Omit it when using cardToken. Maximum length: 2.
        """
        return self.__expiry_month

    @expiry_month.setter
    def expiry_month(self, value):
        self.__expiry_month = value
    @property
    def expiry_year(self):
        """
        The two-digit expiration year, such as 30 for 2030. Required for plaintext card input. Omit it when using cardToken. Maximum length: 2.
        """
        return self.__expiry_year

    @expiry_year.setter
    def expiry_year(self, value):
        self.__expiry_year = value
    @property
    def card_brand(self):
        """
        The card brand: VISA or MASTERCARD. Required for plaintext card input. Optional with cardToken; if supplied, it must match the token brand. Maximum length: 64.
        """
        return self.__card_brand

    @card_brand.setter
    def card_brand(self, value):
        self.__card_brand = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "card_no") and self.card_no is not None:
            params['cardNo'] = self.card_no
        if hasattr(self, "cvv") and self.cvv is not None:
            params['cvv'] = self.cvv
        if hasattr(self, "expiry_month") and self.expiry_month is not None:
            params['expiryMonth'] = self.expiry_month
        if hasattr(self, "expiry_year") and self.expiry_year is not None:
            params['expiryYear'] = self.expiry_year
        if hasattr(self, "card_brand") and self.card_brand is not None:
            params['cardBrand'] = self.card_brand
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'cardNo' in response_body:
            self.__card_no = response_body['cardNo']
        if 'cvv' in response_body:
            self.__cvv = response_body['cvv']
        if 'expiryMonth' in response_body:
            self.__expiry_month = response_body['expiryMonth']
        if 'expiryYear' in response_body:
            self.__expiry_year = response_body['expiryYear']
        if 'cardBrand' in response_body:
            self.__card_brand = response_body['cardBrand']
