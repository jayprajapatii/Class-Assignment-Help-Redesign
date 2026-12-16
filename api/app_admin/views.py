from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from web.apps.enquiries.models import Enquiry

@staff_member_required
def summary(request):
    return JsonResponse({
        "total_enquiries": Enquiry.objects.count(),
        "new_enquiries": Enquiry.objects.filter(status="new").count(),
    })
