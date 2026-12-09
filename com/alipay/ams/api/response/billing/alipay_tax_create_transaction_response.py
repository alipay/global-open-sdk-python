import json
from com.alipay.ams.api.model.result import Result



from com.alipay.ams.api.response.alipay_response import AlipayResponse

class AlipayTaxCreateTransactionResponse(AlipayResponse):
    def __init__(self, rsp_body):
        super(AlipayResponse, self).__init__() 

        self.__result = None  # type: Result
        self.__tax_calculation_id = None  # type: str
        self.__collection_id = None  # type: str
        self.__confirmed_time = None  # type: str
        self.parse_rsp_body(rsp_body) 


    @property
    def result(self):
        """Gets the result of this AlipayTaxCreateTransactionResponse.
        
        """
        return self.__result

    @result.setter
    def result(self, value):
        self.__result = value
    @property
    def tax_calculation_id(self):
        """
        The saved original tax calculation ID. Returned only on success (S).
        """
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value
    @property
    def collection_id(self):
        """
        The Antom ID of the recorded collection. Match it to taxTransactionId on a TRANSACTION inquiry row. Returned only on success (S).
        """
        return self.__collection_id

    @collection_id.setter
    def collection_id(self, value):
        self.__collection_id = value
    @property
    def confirmed_time(self):
        """
        The saved Antom finalization time in UTC Z, with optional fractional seconds. Returned only on success (S) and unchanged on replay.
        """
        return self.__confirmed_time

    @confirmed_time.setter
    def confirmed_time(self, value):
        self.__confirmed_time = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "result") and self.result is not None:
            params['result'] = self.result
        if hasattr(self, "tax_calculation_id") and self.tax_calculation_id is not None:
            params['taxCalculationId'] = self.tax_calculation_id
        if hasattr(self, "collection_id") and self.collection_id is not None:
            params['collectionId'] = self.collection_id
        if hasattr(self, "confirmed_time") and self.confirmed_time is not None:
            params['confirmedTime'] = self.confirmed_time
        return params


    def parse_rsp_body(self, response_body):
        response_body = super(AlipayTaxCreateTransactionResponse, self).parse_rsp_body(response_body)
        if 'result' in response_body:
            self.__result = Result()
            self.__result.parse_rsp_body(response_body['result'])
        if 'taxCalculationId' in response_body:
            self.__tax_calculation_id = response_body['taxCalculationId']
        if 'collectionId' in response_body:
            self.__collection_id = response_body['collectionId']
        if 'confirmedTime' in response_body:
            self.__confirmed_time = response_body['confirmedTime']
