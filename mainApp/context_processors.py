from django.conf import settings


def contact(request):
    """Business contact details available in every template."""
    number = getattr(settings, "CONTACT_WHATSAPP", "")
    return {
        "CONTACT_WHATSAPP": number,
        "CONTACT_PHONE": f"+{number}" if number else "",
    }
