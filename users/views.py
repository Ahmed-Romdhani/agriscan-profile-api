from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import UserProfileSerializer


class UserProfileView(APIView):
    """
    GET /api/user/profile/
    
    Returns the authenticated user's profile data
    Requires JWT access token authentication
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Retrieve the current user's profile data"""
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)
