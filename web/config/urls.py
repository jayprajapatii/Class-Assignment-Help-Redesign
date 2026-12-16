from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("web.apps.content.urls")),
    path("learners/", include("web.apps.learners.urls")),
    path("", include("web.apps.learners.urls")),
    path("enquiries/", include("web.apps.enquiries.urls")),
    path("admin-panel/", include("web.apps.admin_web.urls")),
    path("api/", include("api.resources.urls")),
    path("api/auth/", include("api.authentication.urls")),
    path("api/enquiries/", include("api.enquiries.urls")),
    path("api/admin/", include("api.app_admin.urls")),
]
