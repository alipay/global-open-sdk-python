import json




class AccountRiskEnv:
    def __init__(self):
        
        self.__terminal_type = None  # type: str
        self.__device_token_id = None  # type: str
        self.__client_ip = None  # type: str
        

    @property
    def terminal_type(self):
        """
        Terminal type. Required when env is provided. Maximum length: 32 characters.
        """
        return self.__terminal_type

    @terminal_type.setter
    def terminal_type(self, value):
        self.__terminal_type = value
    @property
    def device_token_id(self):
        """
        Device token identifier. Maximum length: 64 characters.
        """
        return self.__device_token_id

    @device_token_id.setter
    def device_token_id(self, value):
        self.__device_token_id = value
    @property
    def client_ip(self):
        """
        Client IP address. Maximum length: 64 characters.
        """
        return self.__client_ip

    @client_ip.setter
    def client_ip(self, value):
        self.__client_ip = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "terminal_type") and self.terminal_type is not None:
            params['terminalType'] = self.terminal_type
        if hasattr(self, "device_token_id") and self.device_token_id is not None:
            params['deviceTokenId'] = self.device_token_id
        if hasattr(self, "client_ip") and self.client_ip is not None:
            params['clientIp'] = self.client_ip
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'terminalType' in response_body:
            self.__terminal_type = response_body['terminalType']
        if 'deviceTokenId' in response_body:
            self.__device_token_id = response_body['deviceTokenId']
        if 'clientIp' in response_body:
            self.__client_ip = response_body['clientIp']
