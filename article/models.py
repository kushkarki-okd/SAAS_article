from django.db import models
from django_tenants.models import TenantMixin,DomainMixin

# Create your models here.
class Client(TenantMixin):
    Name=models.CharField(max_length=30)
    Email=models.EmailField()
    profile_picture = models.ImageField(upload_to="tenant_profiles/", blank=True, null=True)
    paid_until = models.DateField(null=True,blank=True)  # For subscription tracking
    on_trial = models.BooleanField(default=True)
    created_on = models.DateField(auto_now_add=True)

    # Required for django-tenants: auto-creates schema on save
    auto_create_schema = True               

class Domain(DomainMixin):
    pass
# Create your models here.
class GlobalArticle(models.Model):
    tenant_name = models.CharField(max_length=255)
    tenant_profile_picture = models.ImageField(upload_to="tenant_profiles/", null=True, blank=True)
    title = models.CharField(max_length=255,null=True)
    content = models.TextField()
    summary = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    cover_photo = models.ImageField(upload_to="global_covers/", null=True, blank=True)

    def __str__(self):
        return f"{self.tenant_name} - {self.title}"



# shared_app/models.py
class Feedback(models.Model):
    article = models.ForeignKey(GlobalArticle, on_delete=models.CASCADE, related_name="feedbacks")
    name = models.CharField(max_length=100)  # or link to user if you have auth
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
