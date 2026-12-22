from django.conf import settings
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.shortcuts import redirect, render

from .models import ContactMessage


def home(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message_text = request.POST.get("message", "").strip()

        if not name or not email or not message_text:
            messages.error(request, "Please complete all fields.")
        elif len(name) > 120:
            messages.error(request, "Please keep your name under 120 characters.")
        else:
            try:
                validate_email(email)
            except ValidationError:
                messages.error(request, "Please enter a valid email address.")
            else:
                contact_message = ContactMessage.objects.create(
                    name=name,
                    email=email,
                    message=message_text,
                )
                try:
                    send_mail(
                        subject=f"New portfolio message from {contact_message.name}",
                        message=(
                            f"Name: {contact_message.name}\n"
                            f"Email: {contact_message.email}\n\n"
                            f"Message:\n{contact_message.message}"
                        ),
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[settings.CONTACT_EMAIL],
                        fail_silently=False,
                    )
                    messages.success(request, "Thank you! Your message has been sent successfully.")
                except Exception:
                    # The message is already safely stored in the database.
                    messages.warning(
                        request,
                        "Your message was saved. Email notification is not configured yet; thank you!",
                    )
        return redirect("home")

    return render(request, "portfolio/home.html")
