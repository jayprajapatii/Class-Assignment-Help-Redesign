from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from web.apps.enquiries.models import Enquiry

@staff_member_required
def dashboard(request):
    context = {
        "total_enquiries": Enquiry.objects.count(),
        "new_enquiries": Enquiry.objects.filter(status="new").count(),
        "recent_enquiries": Enquiry.objects.all()[:10],
    }
    return render(request, "admin_web/dashboard.html", context)
