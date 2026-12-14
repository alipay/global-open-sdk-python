import json
from com.alipay.ams.api.model.agentic_bind_card import AgenticBindCard




class AgenticBindPaymentMethodDetail:
    def __init__(self):
        
        self.__card = None  # type: AgenticBindCard
        self.__card_token = None  # type: str
        

    @property
    def card(self):
        """Gets the card of this AgenticBindPaymentMethodDetail.
        
        """
        return self.__card

    @card.setter
    def card(self, value):
        self.__card = value
    @property
    def card_token(self):
        """
        The UCP Tokenize card token. Required for token input; pass it unchanged. Omit it for plaintext card input. It is a sibling of card. Maximum length: 128.
        """
        return self.__card_token

    @card_token.setter
    def card_token(self, value):
        self.__card_token = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "card") and self.card is not None:
            params['card'] = self.card
        if hasattr(self, "card_token") and self.card_token is not None:
            params['cardToken'] = self.card_token
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'card' in response_body:
            self.__card = AgenticBindCard()
            self.__card.parse_rsp_body(response_body['card'])
        if 'cardToken' in response_body:
            self.__card_token = response_body['cardToken']
