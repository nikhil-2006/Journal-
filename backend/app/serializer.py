from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        models = User 
        fields = '__all__'

class RegisterSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length = 50)
    email = serializers.EmailField(unique = TRUE)
    password = serializers.CharField(max_length = 50)