from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class ProfileSerializer(serializers.ModelSerializer):
    # User model se username nikalne ke liye
    username = serializers.CharField(source='user.username', read_only=True)
    
    # Referrer ka username dikhane ke liye (Optional)
    referred_by_username = serializers.CharField(source='referred_by.user.username', read_only=True, allow_null=True)

    class Meta:
        model = Profile
        fields = [
            'username', 
            'referral_code', 
            'referred_by_username',
            'level1', 
            'level2', 
            'level3', 
            'level4', 
            'level5'
        ]