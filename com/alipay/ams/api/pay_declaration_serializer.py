"""Serialize the existing Boolean preference as strings only for pay requests."""
import json

_PAY_PATHS = {
    "/ams/api/v1/payments/pay",
    "/ams/sandbox/api/v1/payments/pay",
    "/v1/payments/pay",
}


def serialize_request(request):
    if request.path not in _PAY_PATHS:
        return request.to_ams_json()
    params = dict(request.to_ams_dict())
    order = params.get("order")
    if order is not None:
        if hasattr(order, "to_ams_dict"):
            order = order.to_ams_dict()
        if isinstance(order, dict):
            order = dict(order)
            preference = order.get("needDeclaration")
            if isinstance(preference, bool):
                order["needDeclaration"] = "true" if preference else "false"
            params["order"] = order
    return json.dumps(params, default=lambda value: value.to_ams_dict(), indent=3)
