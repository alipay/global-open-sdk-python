import json
from com.alipay.ams.api.model.address import Address
from com.alipay.ams.api.model.store import Store
from com.alipay.ams.api.model.merchant_type import MerchantType
from com.alipay.ams.api.model.account_last_modified import AccountLastModified




class Merchant:
    def __init__(self):
        
        self.__reference_merchant_id = None  # type: str
        self.__merchant_mcc = None  # type: str
        self.__merchant_name = None  # type: str
        self.__merchant_display_name = None  # type: str
        self.__merchant_address = None  # type: Address
        self.__merchant_register_date = None  # type: str
        self.__store = None  # type: Store
        self.__merchant_type = None  # type: MerchantType
        self.__number_of_trades = None  # type: int
        self.__account_last_modified = None  # type: AccountLastModified
        self.__merchant_url = None  # type: str
        self.__merchant_country_code = None  # type: str
        self.__merchant_region = None  # type: str
        

    @property
    def reference_merchant_id(self):
        """Gets the reference_merchant_id of this Merchant.
        
        """
        return self.__reference_merchant_id

    @reference_merchant_id.setter
    def reference_merchant_id(self, value):
        self.__reference_merchant_id = value
    @property
    def merchant_mcc(self):
        """Gets the merchant_mcc of this Merchant.
        
        """
        return self.__merchant_mcc

    @merchant_mcc.setter
    def merchant_mcc(self, value):
        self.__merchant_mcc = value
    @property
    def merchant_name(self):
        """Gets the merchant_name of this Merchant.
        
        """
        return self.__merchant_name

    @merchant_name.setter
    def merchant_name(self, value):
        self.__merchant_name = value
    @property
    def merchant_display_name(self):
        """Gets the merchant_display_name of this Merchant.
        
        """
        return self.__merchant_display_name

    @merchant_display_name.setter
    def merchant_display_name(self, value):
        self.__merchant_display_name = value
    @property
    def merchant_address(self):
        """Gets the merchant_address of this Merchant.
        
        """
        return self.__merchant_address

    @merchant_address.setter
    def merchant_address(self, value):
        self.__merchant_address = value
    @property
    def merchant_register_date(self):
        """Gets the merchant_register_date of this Merchant.
        
        """
        return self.__merchant_register_date

    @merchant_register_date.setter
    def merchant_register_date(self, value):
        self.__merchant_register_date = value
    @property
    def store(self):
        """Gets the store of this Merchant.
        
        """
        return self.__store

    @store.setter
    def store(self, value):
        self.__store = value
    @property
    def merchant_type(self):
        """Gets the merchant_type of this Merchant.
        
        """
        return self.__merchant_type

    @merchant_type.setter
    def merchant_type(self, value):
        self.__merchant_type = value
    @property
    def number_of_trades(self):
        """
        The number of orders completed by the merchant in the past 12 months. When using KLARNA for an e-commerce merchant, this field is required. Value range: 0 to unlimited.
        """
        return self.__number_of_trades

    @number_of_trades.setter
    def number_of_trades(self, value):
        self.__number_of_trades = value
    @property
    def account_last_modified(self):
        """Gets the account_last_modified of this Merchant.
        
        """
        return self.__account_last_modified

    @account_last_modified.setter
    def account_last_modified(self, value):
        self.__account_last_modified = value
    @property
    def merchant_url(self):
        """
        Merchant website URL.
        """
        return self.__merchant_url

    @merchant_url.setter
    def merchant_url(self, value):
        self.__merchant_url = value
    @property
    def merchant_country_code(self):
        """
        ISO 3166-1 alpha-2 merchant country or region code.
        """
        return self.__merchant_country_code

    @merchant_country_code.setter
    def merchant_country_code(self, value):
        self.__merchant_country_code = value
    @property
    def merchant_region(self):
        """
        Country or region where the merchant operates. Use an ISO 3166-1 alpha-2 two-letter code. Maximum length: 2 characters.
        """
        return self.__merchant_region

    @merchant_region.setter
    def merchant_region(self, value):
        self.__merchant_region = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "reference_merchant_id") and self.reference_merchant_id is not None:
            params['referenceMerchantId'] = self.reference_merchant_id
        if hasattr(self, "merchant_mcc") and self.merchant_mcc is not None:
            params['merchantMCC'] = self.merchant_mcc
        if hasattr(self, "merchant_name") and self.merchant_name is not None:
            params['merchantName'] = self.merchant_name
        if hasattr(self, "merchant_display_name") and self.merchant_display_name is not None:
            params['merchantDisplayName'] = self.merchant_display_name
        if hasattr(self, "merchant_address") and self.merchant_address is not None:
            params['merchantAddress'] = self.merchant_address
        if hasattr(self, "merchant_register_date") and self.merchant_register_date is not None:
            params['merchantRegisterDate'] = self.merchant_register_date
        if hasattr(self, "store") and self.store is not None:
            params['store'] = self.store
        if hasattr(self, "merchant_type") and self.merchant_type is not None:
            params['merchantType'] = self.merchant_type
        if hasattr(self, "number_of_trades") and self.number_of_trades is not None:
            params['numberOfTrades'] = self.number_of_trades
        if hasattr(self, "account_last_modified") and self.account_last_modified is not None:
            params['accountLastModified'] = self.account_last_modified
        if hasattr(self, "merchant_url") and self.merchant_url is not None:
            params['merchantUrl'] = self.merchant_url
        if hasattr(self, "merchant_country_code") and self.merchant_country_code is not None:
            params['merchantCountryCode'] = self.merchant_country_code
        if hasattr(self, "merchant_region") and self.merchant_region is not None:
            params['merchantRegion'] = self.merchant_region
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'referenceMerchantId' in response_body:
            self.__reference_merchant_id = response_body['referenceMerchantId']
        if 'merchantMCC' in response_body:
            self.__merchant_mcc = response_body['merchantMCC']
        if 'merchantName' in response_body:
            self.__merchant_name = response_body['merchantName']
        if 'merchantDisplayName' in response_body:
            self.__merchant_display_name = response_body['merchantDisplayName']
        if 'merchantAddress' in response_body:
            self.__merchant_address = Address()
            self.__merchant_address.parse_rsp_body(response_body['merchantAddress'])
        if 'merchantRegisterDate' in response_body:
            self.__merchant_register_date = response_body['merchantRegisterDate']
        if 'store' in response_body:
            self.__store = Store()
            self.__store.parse_rsp_body(response_body['store'])
        if 'merchantType' in response_body:
            merchant_type_temp = MerchantType.value_of(response_body['merchantType'])
            self.__merchant_type = merchant_type_temp
        if 'numberOfTrades' in response_body:
            self.__number_of_trades = response_body['numberOfTrades']
        if 'accountLastModified' in response_body:
            self.__account_last_modified = AccountLastModified()
            self.__account_last_modified.parse_rsp_body(response_body['accountLastModified'])
        if 'merchantUrl' in response_body:
            self.__merchant_url = response_body['merchantUrl']
        if 'merchantCountryCode' in response_body:
            self.__merchant_country_code = response_body['merchantCountryCode']
        if 'merchantRegion' in response_body:
            self.__merchant_region = response_body['merchantRegion']
