from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework import status
from .serializers import LoginSerializer


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            user = authenticate(username=username, password=password)

            if user:
                # ✅ Treat both superuser and staff as admin
                if user.is_superuser or user.is_staff:
                    role = "admin"
                else:
                    role = "user"

                # Create or get token
                token, _ = Token.objects.get_or_create(user=user)

                # Response including role
                return Response(
                    {
                        "status": "success",
                        "code": status.HTTP_200_OK,
                        "message": "Login successful",
                        "token": token.key,
                        "userID": user.pk,
                        "username": user.username,
                        "role": role,
                    },
                    status=status.HTTP_200_OK,
                )

            # Invalid credentials
            return Response(
                {
                    "status": "failed",
                    "code": status.HTTP_400_BAD_REQUEST,
                    "message": "Invalid credentials",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Invalid serializer data
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
