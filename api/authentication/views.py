from django.http import JsonResponse
from django.views.decorators.http import require_GET

@require_GET
def current_user(request):
    if not request.user.is_authenticated:
        return JsonResponse({"authenticated": False}, status=401)
    return JsonResponse({
        "authenticated": True,
        "id": request.user.pk,
        "username": request.user.get_username(),
        "email": request.user.email,
        "is_staff": request.user.is_staff,
    })
