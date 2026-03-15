from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import UserSerializer, RegisterSerializer
from .services import createUser

@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data = request.data)

    if serializer.is_valid():
        user = createUser(serializer.validated_data)
        return Response(UserSerializer(user).data)

    return Response(serializer.error, status = 400)