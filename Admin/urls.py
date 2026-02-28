from django.urls import path
from .views import MediaListView, MediaCreateView

urlpatterns = [
    path("allmedia/", MediaListView.as_view(), name="media-list"),  # GET
    path("addmedia/", MediaCreateView.as_view(), name="media-create"),  # POST
]
