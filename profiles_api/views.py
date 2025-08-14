from rest_framework import viewsets, authentication, permissions
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response

from .models import UserProfile
from .serializers import UserProfileSerializer

class CustomAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        # request.data mutable yapmaya gerek yok, doğrudan yeni bir dict oluşturuyoruz
        data = request.data.copy()
        
        # Eğer email gönderilmişse username olarak kullan
        if 'email' in data and 'username' not in data:
            data['username'] = data['email']
        
        serializer = self.serializer_class(data=data,
                                        context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'email': user.email,
            'username': user.username
        })
class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = UserProfileSerializer
    queryset = UserProfile.objects.all()
    authentication_classes = (authentication.TokenAuthentication,)
    permission_classes = (permissions.IsAuthenticated,)
