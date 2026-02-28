from django.urls import path
from .views import RegistrationListCreateView

urlpatterns = [
    # List all & Create new registration
    path(
        "registrations/",
        RegistrationListCreateView.as_view(),
        name="registration-list-create",
    ),
]
