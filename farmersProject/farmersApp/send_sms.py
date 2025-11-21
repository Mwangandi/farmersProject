import os
import requests
from dotenv import load_dotenv

load_dotenv()


sms_gateway_url = os.getenv("GATEWAY_URL")
api_key = os.getenv("API")
partner_id = os.getenv("PARTNER_ID")
shortcode = os.getenv("SHORTCODE")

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



@login_required
def send_sms_view(request, farmer_id):
    farmer = get_object_or_404(Farmer, id=farmer_id)
    
    if request.method == 'POST':
        form = SendSMSForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            success, response = send_sms(farmer.phone, message)
            if success:
                SMSLog.objects.create(phone=farmer.phone, message=message)
                messages.success(request, "SMS sent successfully.")
                return redirect('farmer_list')
            else:
                messages.error(request, f"Failed to send SMS: {response}")
            return redirect('farmer_list')
    else:
        form = SendSMSForm()
    return render(request, 'send_sms.html', {'form': form, 'farmer': farmer})


# model for sms log table
class SMSLog(models.Model):
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
