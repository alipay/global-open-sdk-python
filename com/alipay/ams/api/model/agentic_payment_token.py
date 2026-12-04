import json




class AgenticPaymentToken:
    def __init__(self):
        
        self.__token = None  # type: str
        self.__token_expiration_year = None  # type: str
        self.__token_expiration_month = None  # type: str
        self.__token_expiration = None  # type: str
        self.__status = None  # type: str
        self.__dynamic_data_type = None  # type: str
        self.__dynamic_data_value = None  # type: str
        

    @property
    def token(self):
        """
        Payment credential value. Returned for S; card payment methods return a network token or DPAN. Maximum length: 64 characters.
        """
        return self.__token

    @token.setter
    def token(self, value):
        self.__token = value
    @property
    def token_expiration_year(self):
        """
        Expiration year in YYYY format. Returned for successful card payment methods; omitted for wallets. Maximum length: 4 characters.
        """
        return self.__token_expiration_year

    @token_expiration_year.setter
    def token_expiration_year(self, value):
        self.__token_expiration_year = value
    @property
    def token_expiration_month(self):
        """
        Expiration month in MM format, from 01 to 12. Returned for successful card payment methods; omitted for wallets. Maximum length: 2 characters.
        """
        return self.__token_expiration_month

    @token_expiration_month.setter
    def token_expiration_month(self, value):
        self.__token_expiration_month = value
    @property
    def token_expiration(self):
        """
        Credential expiration timestamp as an ISO 8601 string with a timezone. Returned when resultStatus is S. Maximum length: 64 characters.
        """
        return self.__token_expiration

    @token_expiration.setter
    def token_expiration(self, value):
        self.__token_expiration = value
    @property
    def status(self):
        """
        Availability status of the payment credential. Maximum length: 64 characters.
        """
        return self.__status

    @status.setter
    def status(self, value):
        self.__status = value
    @property
    def dynamic_data_type(self):
        """
        Dynamic cryptogram type. Returned for S + CARD; omitted for wallets. Values: DAVV, TAVV, CARD_APPLICATION_CRYPTOGRAM_SHORT_FORM, DYNAMIC_CARD_SECURITY_CODE. Maximum length: 64 characters.
        """
        return self.__dynamic_data_type

    @dynamic_data_type.setter
    def dynamic_data_type(self, value):
        self.__dynamic_data_type = value
    @property
    def dynamic_data_value(self):
        """
        Dynamic cryptogram value. Returned for successful card payment methods; omitted for wallets. Maximum length: 64 characters.
        """
        return self.__dynamic_data_value

    @dynamic_data_value.setter
    def dynamic_data_value(self, value):
        self.__dynamic_data_value = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "token") and self.token is not None:
            params['token'] = self.token
        if hasattr(self, "token_expiration_year") and self.token_expiration_year is not None:
            params['tokenExpirationYear'] = self.token_expiration_year
        if hasattr(self, "token_expiration_month") and self.token_expiration_month is not None:
            params['tokenExpirationMonth'] = self.token_expiration_month
        if hasattr(self, "token_expiration") and self.token_expiration is not None:
            params['tokenExpiration'] = self.token_expiration
        if hasattr(self, "status") and self.status is not None:
            params['status'] = self.status
        if hasattr(self, "dynamic_data_type") and self.dynamic_data_type is not None:
            params['dynamicDataType'] = self.dynamic_data_type
        if hasattr(self, "dynamic_data_value") and self.dynamic_data_value is not None:
            params['dynamicDataValue'] = self.dynamic_data_value
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'token' in response_body:
            self.__token = response_body['token']
        if 'tokenExpirationYear' in response_body:
            self.__token_expiration_year = response_body['tokenExpirationYear']
        if 'tokenExpirationMonth' in response_body:
            self.__token_expiration_month = response_body['tokenExpirationMonth']
        if 'tokenExpiration' in response_body:
            self.__token_expiration = response_body['tokenExpiration']
        if 'status' in response_body:
            self.__status = response_body['status']
        if 'dynamicDataType' in response_body:
            self.__dynamic_data_type = response_body['dynamicDataType']
        if 'dynamicDataValue' in response_body:
            self.__dynamic_data_value = response_body['dynamicDataValue']
