from django.db import models
from ckeditor.fields import RichTextField
from django.contrib.auth.models import User


class Article(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True, blank=True)
    title = models.CharField(max_length=200,null=True,blank=True)
    content = RichTextField(config_name='default',blank=True ,null=True)   # CKEditor field
    cover_photo = models.ImageField(upload_to='covers/', null=True, blank=True)
    status_choice = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]
    status = models.CharField(max_length=20, choices=status_choice, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)
    summary = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title
