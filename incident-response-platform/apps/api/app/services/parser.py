import re


def parse_log(raw_log: str):

    pattern = r"(\d{2}:\d{2})\s(.+)"

    match = re.match(pattern, raw_log)

    if not match:
        return None

    timestamp = match.group(1)

    message = match.group(2)

    severity = "info"

    if "error" in message.lower():
        severity = "error"

    elif "fail" in message.lower():
        severity = "critical"

    service = "unknown"

    if "checkout-service" in message:
        service = "checkout-service"

    elif "payment-service" in message:
        service = "payment-service"

    return {
        "timestamp": timestamp,
        "service": service,
        "severity": severity,
        "message": message
    }