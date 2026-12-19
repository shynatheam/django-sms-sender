
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
from django.views.decorators.http import require_POST

from .forms import SMSForm
from .models import SMSHistory
from .services import send_sms


def home(request):
    if request.method == "POST":
        form = SMSForm(request.POST)

        if form.is_valid():
            phone = form.cleaned_data["phone_number"]
            message = form.cleaned_data["message"]

            result = send_sms(phone, message)

            if result["success"]:
                status = "queued" if result.get("queued") else "accepted"

                SMSHistory.objects.create(
                    phone_number=phone,
                    message=message,
                    status=status,
                    message_id=result.get("message_id")
                )

                if status == "queued":
                    messages.warning(
                        request,
                        "SMS accepted and queued. Your phone will send it when reconnected."
                    )
                else:
                    messages.success(
                        request,
                        "SMS accepted by your phone for sending. This does not confirm delivery."
                    )

                return redirect("home")

            SMSHistory.objects.create(
                phone_number=phone,
                message=message,
                status="failed",
                error_message=result["error"]
            )

            messages.error(request, result["error"])

    else:
        form = SMSForm()

    history = SMSHistory.objects.all()[:10]

    # Dashboard statistics
    stats = {
        "total": SMSHistory.objects.count(),
        "accepted": SMSHistory.objects.filter(status="accepted").count(),
        "queued": SMSHistory.objects.filter(status="queued").count(),
        "failed": SMSHistory.objects.filter(status="failed").count(),
    }

    return render(request, "sms_app/home.html", {
        "form": form,
        "history": history,
        "stats": stats,
    })


@require_POST
def clear_history(request):
    SMSHistory.objects.all().delete()
    messages.success(request, "Recent SMS history cleared successfully.")
    return redirect("home")
