import json
from com.alipay.ams.api.model.agentic_decline_threshold import AgenticDeclineThreshold
from com.alipay.ams.api.model.agentic_intent_merchant import AgenticIntentMerchant
from com.alipay.ams.api.model.agentic_intent_merchant import AgenticIntentMerchant




class AgenticMandateIntent:
    def __init__(self):
        
        self.__decline_threshold = None  # type: AgenticDeclineThreshold
        self.__effective_from_time = None  # type: str
        self.__effective_until_time = None  # type: str
        self.__preferred_merchant = None  # type: AgenticIntentMerchant
        self.__allowed_merchant = None  # type: [AgenticIntentMerchant]
        self.__consumer_prompt = None  # type: str
        self.__intent_desc = None  # type: str
        

    @property
    def decline_threshold(self):
        """Gets the decline_threshold of this AgenticMandateIntent.
        
        """
        return self.__decline_threshold

    @decline_threshold.setter
    def decline_threshold(self, value):
        self.__decline_threshold = value
    @property
    def effective_from_time(self):
        """
        Start time of the intent as an ISO 8601 string with a timezone.
        """
        return self.__effective_from_time

    @effective_from_time.setter
    def effective_from_time(self, value):
        self.__effective_from_time = value
    @property
    def effective_until_time(self):
        """
        Expiration time of the intent as an ISO 8601 string with a timezone. It must be later than the current time.
        """
        return self.__effective_until_time

    @effective_until_time.setter
    def effective_until_time(self, value):
        self.__effective_until_time = value
    @property
    def preferred_merchant(self):
        """Gets the preferred_merchant of this AgenticMandateIntent.
        
        """
        return self.__preferred_merchant

    @preferred_merchant.setter
    def preferred_merchant(self, value):
        self.__preferred_merchant = value
    @property
    def allowed_merchant(self):
        """
        Allowed merchants for autonomous authorization. Do not supply an empty array. Deduplicate by referenceMerchantId or normalized domain.
        """
        return self.__allowed_merchant

    @allowed_merchant.setter
    def allowed_merchant(self, value):
        self.__allowed_merchant = value
    @property
    def consumer_prompt(self):
        """
        Original intent provided by the user. Maximum length: 4096 characters.
        """
        return self.__consumer_prompt

    @consumer_prompt.setter
    def consumer_prompt(self, value):
        self.__consumer_prompt = value
    @property
    def intent_desc(self):
        """
        Summary of the user authorization intent.
        """
        return self.__intent_desc

    @intent_desc.setter
    def intent_desc(self, value):
        self.__intent_desc = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "decline_threshold") and self.decline_threshold is not None:
            params['declineThreshold'] = self.decline_threshold
        if hasattr(self, "effective_from_time") and self.effective_from_time is not None:
            params['effectiveFromTime'] = self.effective_from_time
        if hasattr(self, "effective_until_time") and self.effective_until_time is not None:
            params['effectiveUntilTime'] = self.effective_until_time
        if hasattr(self, "preferred_merchant") and self.preferred_merchant is not None:
            params['preferredMerchant'] = self.preferred_merchant
        if hasattr(self, "allowed_merchant") and self.allowed_merchant is not None:
            params['allowedMerchant'] = self.allowed_merchant
        if hasattr(self, "consumer_prompt") and self.consumer_prompt is not None:
            params['consumerPrompt'] = self.consumer_prompt
        if hasattr(self, "intent_desc") and self.intent_desc is not None:
            params['intentDesc'] = self.intent_desc
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'declineThreshold' in response_body:
            self.__decline_threshold = AgenticDeclineThreshold()
            self.__decline_threshold.parse_rsp_body(response_body['declineThreshold'])
        if 'effectiveFromTime' in response_body:
            self.__effective_from_time = response_body['effectiveFromTime']
        if 'effectiveUntilTime' in response_body:
            self.__effective_until_time = response_body['effectiveUntilTime']
        if 'preferredMerchant' in response_body:
            self.__preferred_merchant = AgenticIntentMerchant()
            self.__preferred_merchant.parse_rsp_body(response_body['preferredMerchant'])
        if 'allowedMerchant' in response_body:
            self.__allowed_merchant = []
            for item in response_body['allowedMerchant']:
                obj = AgenticIntentMerchant()
                obj.parse_rsp_body(item)
                self.__allowed_merchant.append(obj)
        if 'consumerPrompt' in response_body:
            self.__consumer_prompt = response_body['consumerPrompt']
        if 'intentDesc' in response_body:
            self.__intent_desc = response_body['intentDesc']
