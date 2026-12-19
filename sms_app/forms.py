
import re
from django import forms


class SMSForm(forms.Form):
    phone_number = forms.CharField(
        label="Recipient Phone Number",
        max_length=20,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "09XXXXXXXXX or +639XXXXXXXXX"
        })
    )

    message = forms.CharField(
        label="Message",
        max_length=480,
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "placeholder": "Type your SMS message...",
            "rows": 5
        })
    )

    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"]
        phone = re.sub(r"[\s-]", "", phone)

        if phone.startswith("09") and len(phone) == 11:
            phone = "+63" + phone[1:]
        elif phone.startswith("639"):
            phone = "+" + phone

        if not re.fullmatch(r"\+639\d{9}", phone):
            raise forms.ValidationError(
                "Enter a valid Philippine mobile number."
            )

        return phone
