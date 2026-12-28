import json




class AccountRiskCustomer:
    def __init__(self):
        
        self.__customer_id = None  # type: str
        self.__reference_customer_id = None  # type: str
        self.__email = None  # type: str
        self.__first_name = None  # type: str
        self.__last_name = None  # type: str
        

    @property
    def customer_id(self):
        """
        Antom customer identifier. If provided, it takes precedence over all other customer fields. Otherwise, provide referenceCustomerId or email, or both. Maximum length: 64 characters.
        """
        return self.__customer_id

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value
    @property
    def reference_customer_id(self):
        """
        Merchant customer identifier. Maximum length: 32 characters.
        """
        return self.__reference_customer_id

    @reference_customer_id.setter
    def reference_customer_id(self, value):
        self.__reference_customer_id = value
    @property
    def email(self):
        """
        Customer email address. Maximum length: 256 characters.
        """
        return self.__email

    @email.setter
    def email(self, value):
        self.__email = value
    @property
    def first_name(self):
        """
        Given name. Provide only with consent when customerId is unavailable. Maximum length: 256 characters.
        """
        return self.__first_name

    @first_name.setter
    def first_name(self, value):
        self.__first_name = value
    @property
    def last_name(self):
        """
        Family name. Provide only with consent when customerId is unavailable. Maximum length: 256 characters.
        """
        return self.__last_name

    @last_name.setter
    def last_name(self, value):
        self.__last_name = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "customer_id") and self.customer_id is not None:
            params['customerId'] = self.customer_id
        if hasattr(self, "reference_customer_id") and self.reference_customer_id is not None:
            params['referenceCustomerId'] = self.reference_customer_id
        if hasattr(self, "email") and self.email is not None:
            params['email'] = self.email
        if hasattr(self, "first_name") and self.first_name is not None:
            params['firstName'] = self.first_name
        if hasattr(self, "last_name") and self.last_name is not None:
            params['lastName'] = self.last_name
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'customerId' in response_body:
            self.__customer_id = response_body['customerId']
        if 'referenceCustomerId' in response_body:
            self.__reference_customer_id = response_body['referenceCustomerId']
        if 'email' in response_body:
            self.__email = response_body['email']
        if 'firstName' in response_body:
            self.__first_name = response_body['firstName']
        if 'lastName' in response_body:
            self.__last_name = response_body['lastName']
