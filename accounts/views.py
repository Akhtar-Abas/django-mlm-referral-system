import uuid
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Profile

@api_view(['POST'])
def signup_user(request):
    """
    Handles User Registration and Multi-Level Network Assignment.
    """
    username = request.data.get('username')
    password = request.data.get('password')
    referral_code = request.data.get('referral_code')

    # 1. Validation
    if not username or not password:
        return Response({"error": "Username and password are required."}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists."}, status=status.HTTP_400_BAD_REQUEST)

    # 2. Check Referral Code
    referred_by_profile = None
    if referral_code:
        referred_by_profile = Profile.objects.filter(referral_code=referral_code).first()
        if not referred_by_profile:
            return Response({"error": "Invalid referral code."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # 3. Create User & Profile
        user = User.objects.create_user(username=username, password=password)
        my_refr_code = str(uuid.uuid4())[:8].upper()
        
        Profile.objects.create(
            user=user,
            referral_code=my_refr_code,
            referred_by=referred_by_profile
        )

        # 4. Network Logic (Pushing User ID to Seniors up to 5 Levels)
        if referred_by_profile:
            current_parent = referred_by_profile
            i = 1
            
            while current_parent is not None and i <= 5:
                level_field_name = f'level{i}'
                
                # Fetch list, append ID, and update dynamically
                current_level_list = getattr(current_parent, level_field_name) or []
                current_level_list.append(user.id)
                
                setattr(current_parent, level_field_name, current_level_list)
                current_parent.save()
                
                # Move to next senior (Step Up)
                current_parent = current_parent.referred_by
                i += 1

        return Response({
            "message": "Signup Successful!",
            "your_username": user.username,
            "your_referral_code": my_refr_code
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def get_user_level_data(request, username):
    """
    Returns data for a specific level via query params (e.g., ?level=1).
    """
    requested_level = request.query_params.get('level') 

    try:
        user = User.objects.get(username=username)
        profile = Profile.objects.get(user=user)

        if requested_level:
            level_key = f"level{requested_level}"
            
            if hasattr(profile, level_key):
                data = getattr(profile, level_key)
                return Response({
                    "user": username,
                    "level": requested_level,
                    "count": len(data),
                    "members": data
                })
            return Response({"error": "Invalid level! Range 1-5."}, status=status.HTTP_400_BAD_REQUEST)

        # Default: Summary of all levels
        return Response({
            "summary": {
                "L1": len(profile.level1),
                "L2": len(profile.level2),
                "L3": len(profile.level3),
                "L4": len(profile.level4),
                "L5": len(profile.level5),
            }
        })

    except User.DoesNotExist:
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def get_data(request, username):
    """
    Returns members of the highest level that contains data.
    """
    try:
        user = User.objects.get(username=username)
        profile = Profile.objects.get(user=user)

        max_level_found = 0
        members_list = []
        
        # Checking backwards from 5 to 1
        for i in range(5, 0, -1):
            current_level_data = getattr(profile, f'level{i}')
            if current_level_data and len(current_level_data) > 0:
                max_level_found = i
                members_list = current_level_data
                break

        if max_level_found == 0:
            return Response({"user": username, "status": "No network data found."})

        return Response({
            "user": username,
            "max_active_level": str(max_level_found),
            "members_count": len(members_list),
            "members": members_list
        })

    except User.DoesNotExist:
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)