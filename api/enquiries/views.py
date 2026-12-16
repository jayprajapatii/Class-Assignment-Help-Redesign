import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from web.apps.enquiries.models import Enquiry

@require_POST
def create(request):
    # Session-authenticated requests must include Django's CSRF token.
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Request body must be valid JSON."}, status=400)

    required = ["name", "email", "subject", "message"]
    missing = [key for key in required if not str(data.get(key, "")).strip()]
    if missing:
        return JsonResponse({"error": "Missing required fields.", "fields": missing}, status=400)

    try:
        enquiry = Enquiry.objects.create(
            name=str(data["name"]).strip(),
            email=str(data["email"]).strip(),
            subject=str(data["subject"]).strip(),
            message=str(data["message"]).strip(),
        )
    except Exception:
        return JsonResponse({"error": "Could not save enquiry. Check the submitted values."}, status=400)

    return JsonResponse({"message": "Enquiry created.", "id": enquiry.pk}, status=201)
