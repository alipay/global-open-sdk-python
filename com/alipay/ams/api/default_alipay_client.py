#!/usr/bin/env python
# -*- coding: utf-8 -*-

import json

from com.alipay.ams.api.pay_declaration_serializer import serialize_request

from com.alipay.ams.api._version import USER_AGENT
from com.alipay.ams.api.tools.signature_tool import *
from com.alipay.ams.api.tools.date_tools import *
from com.alipay.ams.api.net.default_http_rpc import *
from com.alipay.ams.api.request_transport_resolver import (
    requires_session_http2,
    allows_unsigned_response,
)


class DefaultAlipayClient(object):

    def __init__(
        self,
        gateway_url,
        client_id,
        merchant_private_key,
        alipay_public_key,
        agent_token=None,
    ):
        self.__gateway_url = gateway_url
        self.__client_id = client_id
        self.__merchant_private_key = merchant_private_key
        self.__alipay_public_key = alipay_public_key
        self.__is_sandbox_mode = client_id.startswith("SANDBOX_")
        self.__agent_token = agent_token
        self.__upload_gateway_url = None

    def set_upload_gateway_url(self, upload_gateway_url):
        from com.alipay.ams.api.file_upload_executor import (
            normalize_explicit_upload_gateway,
        )

        self.__upload_gateway_url = normalize_explicit_upload_gateway(
            upload_gateway_url
        )
        return self

    def upload_file(self, request):
        from com.alipay.ams.api.file_upload_executor import execute_file_upload

        return execute_file_upload(
            request=request,
            gateway_url=self.__gateway_url,
            upload_gateway_url=self.__upload_gateway_url,
            client_id=self.__client_id,
            merchant_private_key=self.__merchant_private_key,
            alipay_public_key=self.__alipay_public_key,
            agent_token=self.__agent_token,
        )

    """
    内部方法，生成请求签名
    """

    def __gen_sign(self, http_method, path, client_id, req_time, req_body):
        try:
            sign_value = sign(
                http_method,
                path,
                client_id,
                req_time,
                req_body,
                self.__merchant_private_key,
            )
        except Exception as e:
            raise AlipayApiException("request sign failed. " + str(e))
        return sign_value

    """
    内部方法，生成请求签名
    """

    def __verify_sign(
        self, http_method, path, client_id, rsp_time, rsp_body, rsp_signature
    ):
        try:
            is_verify = verify(
                http_method,
                path,
                client_id,
                rsp_time,
                rsp_body,
                rsp_signature,
                self.__alipay_public_key,
            )
        except Exception as e:
            raise AlipayApiException("response verify failed. " + str(e))
        return is_verify

    def __assert_response_verified(
        self, http_method, path, client_id, response_time, rsp_body, rsp_signature
    ):
        signature_missing = not rsp_signature
        response_time_missing = not response_time
        if signature_missing and response_time_missing:
            result_status = None
            try:
                result = json.loads(rsp_body).get("result") or {}
                result_status = result.get("resultStatus")
            except Exception:
                result_status = None
            if result_status in ("F", "U"):
                return
            raise AlipayApiException(
                "response data error, unsigned response with resultStatus="
                + str(result_status)
                + " is not accepted."
            )
        if signature_missing or response_time_missing:
            raise AlipayApiException(
                "response data error, incomplete signature headers."
            )

        is_verify = self.__verify_sign(
            http_method, path, client_id, response_time, rsp_body, rsp_signature
        )
        if not is_verify:
            raise AlipayApiException("response signature verify failed.")

    def __parse_header(self, headers):
        for item in headers:
            header_key = item[0]
            if header_key == "signature":
                signature = item[1]
                if signature:
                    signature_item = signature.split("signature=")
                    rsp_signature = signature_item[1]
            if header_key == "response-time":
                response_time = item[1]
            if header_key == "client-id":
                client_id = item[1]

        if "rsp_signature" not in locals():
            raise AlipayApiException("response header exception，signature not exist.")
        if "response_time" not in locals():
            raise AlipayApiException(
                "response header exception，response-time not exist."
            )
        if "client_id" not in locals():
            raise AlipayApiException("response header exception，client-id not exist.")

        return rsp_signature, response_time, client_id

    def execute(self, request):

        if not hasattr(request, "path") or not request.path:
            raise AlipayApiException("invalid path")

        client_id = self.__client_id
        self.__is_sandbox_mode = client_id.startswith("SANDBOX_")
        http_method = request.http_method.value
        # evaluate before adjust_sandbox_url rewrites the path, so the original route is matched
        allow_unsigned_response = allows_unsigned_response(http_method, request.path)
        self.adjust_sandbox_url(request)
        path = request.path
        req_time = get_cur_iso8601_time()
        req_body = serialize_request(request)

        sign_value = self.__gen_sign(http_method, path, client_id, req_time, req_body)

        key_version = DEFAULT_KEY_VERSION
        if hasattr(request, "key_version") and request.key_version:
            key_version = request.key_version

        signature = (
            "algorithm=RSA256,keyVersion=" + key_version + ",signature=" + sign_value
        )
        headers = {
            "Content-type": "application/json; charset=UTF-8",
            "Accept": "text/plain,text/xml,text/javascript,text/html",
            "Cache-Control": "no-cache",
            "Connection": "Keep-Alive",
            "User-Agent": USER_AGENT,
            "Request-Time": req_time,
            "client-id": client_id,
            "Signature": signature,
        }
        if self.__agent_token:
            headers["Agent-Token"] = self.__agent_token

        url = self.__gateway_url + path
        headers, response = do_post(url, headers, req_body)

        rsp_body = response.decode(DEFAULT_CHARSET)

        if allow_unsigned_response:
            return rsp_body

        rsp_signature, response_time, client_id = self.__parse_header(headers)
        self.__assert_response_verified(
            http_method, path, client_id, response_time, rsp_body, rsp_signature
        )

        return rsp_body

    _RESERVED_HEADERS = {
        "signature",
        "client-id",
        "request-time",
        "content-type",
        "agent-token",
        "user-agent",
    }
    # Billing and Meter APIs now support sandbox. Keep the filter logic for future use.
    _SANDBOX_PRODUCTION_PATH_PREFIXES = ()

    def execute_with_headers(self, request, extra_headers=None):

        if not hasattr(request, "path") or not request.path:
            raise AlipayApiException("invalid path")

        http_method = request.http_method.value
        if requires_session_http2(http_method, request.path):
            from com.alipay.ams.api.session_http2_executor import (
                execute_session_http2,
            )

            return execute_session_http2(
                self.__gateway_url, request, extra_headers
            )

        client_id = self.__client_id
        self.__is_sandbox_mode = client_id.startswith("SANDBOX_")
        # evaluate before adjust_sandbox_url rewrites the path, so the original route is matched
        allow_unsigned_response = allows_unsigned_response(http_method, request.path)
        self.adjust_sandbox_url(request)
        path = request.path
        req_time = get_cur_iso8601_time()
        req_body = serialize_request(request)

        sign_value = self.__gen_sign(http_method, path, client_id, req_time, req_body)

        key_version = DEFAULT_KEY_VERSION
        if hasattr(request, "key_version") and request.key_version:
            key_version = request.key_version

        signature = (
            "algorithm=RSA256,keyVersion=" + key_version + ",signature=" + sign_value
        )
        headers = {
            "Content-type": "application/json; charset=UTF-8",
            "Accept": "text/plain,text/xml,text/javascript,text/html",
            "Cache-Control": "no-cache",
            "Connection": "Keep-Alive",
            "User-Agent": USER_AGENT,
            "Request-Time": req_time,
            "client-id": client_id,
            "Signature": signature,
        }
        if self.__agent_token:
            headers["Agent-Token"] = self.__agent_token

        if extra_headers:
            for key, value in extra_headers.items():
                if key is None:
                    continue
                if key.lower() not in self._RESERVED_HEADERS:
                    headers[key] = value

        url = self.__gateway_url + path
        headers, response = do_post(url, headers, req_body)

        rsp_body = response.decode(DEFAULT_CHARSET)

        if allow_unsigned_response:
            return rsp_body

        rsp_signature, response_time, client_id = self.__parse_header(headers)
        self.__assert_response_verified(
            http_method, path, client_id, response_time, rsp_body, rsp_signature
        )

        return rsp_body

    def adjust_sandbox_url(self, request):
        if self.__is_sandbox_mode:
            origin_path = request.path
            if self.__should_use_production_path_in_sandbox(origin_path):
                return
            new_path = origin_path.replace("/ams/api", "/ams/sandbox/api", 1)
            request.path = new_path

    def __should_use_production_path_in_sandbox(self, path):
        return path.startswith(self._SANDBOX_PRODUCTION_PATH_PREFIXES)
