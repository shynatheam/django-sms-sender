
import requests
from django.conf import settings


SIMGATE_URL = "https://api.simgate.app/v1/sms/send"


def send_sms(phone_number, message):
    api_key = settings.SIMGATE_API_KEY
    device_id = settings.SIMGATE_DEVICE_ID

    if not api_key or not device_id:
        return {
            "success": False,
            "error": "SimGate API credentials are missing."
        }

    payload = {
        "deviceId": device_id,
        "phoneNumber": phone_number,
        "message": message
    }

    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            SIMGATE_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        try:
            result = response.json()
        except ValueError:
            result = {}

        if response.status_code in (200, 202) and result.get("success"):
            return {
                "success": True,
                "message_id": result.get("messageId"),
                "queued": result.get("queued", False),
                "message": result.get("message", "SMS accepted.")
            }

        return {
            "success": False,
            "error": result.get(
                "error",
                result.get("message", f"SimGate error: HTTP {response.status_code}")
            )
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "SimGate request timed out."
        }

    except requests.exceptions.RequestException:
        return {
            "success": False,
            "error": "Could not connect to SimGate."
        }
