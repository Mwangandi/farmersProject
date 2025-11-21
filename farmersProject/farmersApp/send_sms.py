import os
import requests


sms_gateway_url = "https://sms.textsms.co.ke/api/services/sendsms/?"
api_key = "fa2ecd0f507471b717736ccf0d357748"
partner_id = 14137
shortcode = "TextSMS"

def send_sms(number, message):
    
    # Check if sms requirements are okay
    if not sms_gateway_url or not api_key:
        return True, "SMS gateway URL or API key is not configured."

    
    try:
        payload = {
            "apikey": api_key,
            "partnerID": partner_id,
            "shortcode": shortcode,
            "mobile": number,
            "message": message
        }
        response = requests.post(sms_gateway_url, data=payload, timeout=10)
        return (response.status_code == 200), response.text
    except Exception as e:
        return False, f"Failed to send sms with error{str(e)}"
    
    
    
# if __name__ == "__main__":
#     send_sms("+254114204714", "Test message from farmers app")
