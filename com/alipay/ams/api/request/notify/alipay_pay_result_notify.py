from com.alipay.ams.api.model.acquirer_info import AcquirerInfo
from com.alipay.ams.api.model.pop_risk_decision_result_info import PopRiskDecisionResultInfo
from com.alipay.ams.api.model.refund_to_bank_info import RefundToBankInfo
from com.alipay.ams.api.model.retry_info import RetryInfo
from com.alipay.ams.api.request.notify.alipay_notify import AlipayNotify


class AlipayPayResultNotify(AlipayNotify):

    def __init__(self, notify_body):
        super(AlipayPayResultNotify, self).__init__()
        self.__payment_request_id = None
        self.__payment_id = None
        self.__payment_amount = None
        self.__payment_create_time = None
        self.__payment_time = None
        self.__customs_declaration_amount = None
        self.__gross_settlement_amount = None
        self.__settlement_quote = None
        self.__psp_customer_info = None
        self.__acquirer_reference_no = None
        self.__payment_result_info = None
        self.__acquirer_info = None  # type: AcquirerInfo
        self.__promotion_result = None
        self.__payment_method_type = None
        self.__metadata = None  # type: str
        self.__subscriptionOrderId = None
        self.__subscription_id = None # type: str
        self.__retry_info = None # type: RetryInfo
        self.__update_request_id = None  # type: str
        self.__auth_expiry_time = None  # type: str
        self.__tax_calculation_id = None  # type: str
        self.__auth_review_status = None  # type: str
        self.__auth_review_source = None  # type: str
        self.__pop_risk_decision_result_info = None  # type: PopRiskDecisionResultInfo
        self.__parse_notify_body(notify_body)

    @property
    def payment_request_id(self):
        return self.__payment_request_id

    @property
    def payment_id(self):
        return self.__payment_id

    @property
    def payment_amount(self):
        return self.__payment_amount

    @property
    def payment_create_time(self):
        return self.__payment_create_time

    @property
    def payment_time(self):
        return self.__payment_time

    @property
    def customs_declaration_amount(self):
        return self.__customs_declaration_amount

    @property
    def gross_settlement_amount(self):
        return self.__gross_settlement_amount

    @property
    def settlement_quote(self):
        return self.__settlement_quote

    @property
    def psp_customer_info(self):
        return self.__psp_customer_info

    @property
    def acquirer_reference_no(self):
        return self.__acquirer_reference_no

    @property
    def payment_result_info(self):
        """Payment result data. The fingerprint is returned when result.resultStatus is S and card details are available; otherwise omitted, never null."""
        return self.__payment_result_info

    @property
    def acquirer_info(self):
        return self.__acquirer_info

    @property
    def promotion_result(self):
        return self.__promotion_result

    @property
    def payment_method_type(self):
        return self.__payment_method_type

    @property
    def metadata(self):
        return self.__metadata

    @property
    def subscription_order_id(self):
        return self.__subscriptionOrderId

    @subscription_order_id.setter
    def subscription_order_id(self, value):
        self.__subscriptionOrderId = value

    @property
    def retry_info(self):
        return self.__retry_info
    @retry_info.setter
    def retry_info(self, value):
        self.__retry_info = value

    @property
    def update_request_id(self):
        return self.__update_request_id

    @update_request_id.setter
    def update_request_id(self, value):
        self.__update_request_id = value

    @property
    def auth_expiry_time(self):
        return self.__auth_expiry_time

    @auth_expiry_time.setter
    def auth_expiry_time(self, value):
        self.__auth_expiry_time = value

    @property
    def tax_calculation_id(self):
        """The tax association ID used for reconciliation and refunds; it does not indicate tax posting, and absence means the payment is not subject to tax."""
        return self.__tax_calculation_id

    @tax_calculation_id.setter
    def tax_calculation_id(self, value):
        self.__tax_calculation_id = value

    @property
    def auth_review_status(self):
        return self.__auth_review_status

    @auth_review_status.setter
    def auth_review_status(self, value):
        self.__auth_review_status = value

    @property
    def auth_review_source(self):
        return self.__auth_review_source

    @auth_review_source.setter
    def auth_review_source(self, value):
        self.__auth_review_source = value

    @property
    def pop_risk_decision_result_info(self):
        return self.__pop_risk_decision_result_info

    @pop_risk_decision_result_info.setter
    def pop_risk_decision_result_info(self, value):
        self.__pop_risk_decision_result_info = value

    def __parse_notify_body(self, notify_body):
        notify = super(AlipayPayResultNotify, self).parse_notify_body(notify_body)
        if "paymentRequestId" in notify:
            self.__payment_request_id = notify["paymentRequestId"]
        if "paymentId" in notify:
            self.__payment_id = notify["paymentId"]
        if "paymentAmount" in notify:
            self.__payment_amount = notify["paymentAmount"]
        if "paymentCreateTime" in notify:
            self.__payment_create_time = notify["paymentCreateTime"]
        if "paymentTime" in notify:
            self.__payment_time = notify["paymentTime"]
        if "customsDeclarationAmount" in notify:
            self.__customs_declaration_amount = notify["customsDeclarationAmount"]
        if "grossSettlementAmount" in notify:
            self.__gross_settlement_amount = notify["grossSettlementAmount"]
        if "settlementQuote" in notify:
            self.__settlement_quote = notify["settlementQuote"]
        if "pspCustomerInfo" in notify:
            self.__psp_customer_info = notify["pspCustomerInfo"]
        if "acquirerReferenceNo" in notify:
            self.__acquirer_reference_no = notify["acquirerReferenceNo"]
        if "paymentResultInfo" in notify:
            self.__payment_result_info = notify["paymentResultInfo"]
        if "acquirerInfo" in notify:
            acquirer_info = AcquirerInfo()
            acquirer_info.parse_rsp_body(notify["acquirerInfo"])
            self.__acquirer_info = acquirer_info
        if "promotionResult" in notify:
            self.__promotion_result = notify["promotionResult"]

        if "paymentMethodType" in notify:
            self.__payment_method_type = notify["paymentMethodType"]
        if "metadata" in notify:
            self.__metadata = notify["metadata"]
        if "subscriptionOrderId" in notify:
            self.__subscriptionOrderId = notify["subscriptionOrderId"]
        if "retryInfo" in notify:
            self.__retry_info = notify["retryInfo"]
        if "updateRequestId" in notify:
            self.__update_request_id = notify["updateRequestId"]
        if "authExpiryTime" in notify:
            self.__auth_expiry_time = notify["authExpiryTime"]
        if "taxCalculationId" in notify:
            self.__tax_calculation_id = notify["taxCalculationId"]
        if "authReviewStatus" in notify:
            self.__auth_review_status = notify["authReviewStatus"]
        if "authReviewSource" in notify:
            self.__auth_review_source = notify["authReviewSource"]
        if "popRiskDecisionResultInfo" in notify:
            self.__pop_risk_decision_result_info = notify["popRiskDecisionResultInfo"]
