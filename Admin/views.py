from django.shortcuts import render
from rest_framework import status, generics
from rest_framework.response import Response
from .models import Media
from .serializers import MediaSerializer


# Create your views here.
# GET all media
class MediaListView(generics.ListAPIView):
    queryset = Media.objects.all().order_by("-created_at")
    serializer_class = MediaSerializer


# POST new media
class MediaCreateView(generics.CreateAPIView):
    queryset = Media.objects.all()
    serializer_class = MediaSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return Response(
            {
                "status": "success",
                "message": "Media uploaded successfully",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )
