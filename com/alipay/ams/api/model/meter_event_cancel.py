import json




class MeterEventCancel:
    def __init__(self):
        
        self.__idempotency_key = None  # type: str
        

    @property
    def idempotency_key(self):
        """
        Original event key for cancellation; preserve the event key across retries.
        """
        return self.__idempotency_key

    @idempotency_key.setter
    def idempotency_key(self, value):
        self.__idempotency_key = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "idempotency_key") and self.idempotency_key is not None:
            params['idempotencyKey'] = self.idempotency_key
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'idempotencyKey' in response_body:
            self.__idempotency_key = response_body['idempotencyKey']
