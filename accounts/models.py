from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    referred_by = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='referrals')
    referral_code = models.CharField(max_length=12, unique=True)
    
  
    level1 = models.JSONField(default=list, blank=True)
    level2 = models.JSONField(default=list, blank=True)
    level3 = models.JSONField(default=list, blank=True)
    level4 = models.JSONField(default=list, blank=True)
    level5 = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.user.username