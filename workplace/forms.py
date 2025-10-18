from django import forms
from .models import Article
from ckeditor.widgets import CKEditorWidget

class ArticleForm(forms.ModelForm):
     content = forms.CharField(
        widget=CKEditorWidget(),
        required=False 
    )
     cover_photo = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(attrs={'id': 'coverInput'})
    )

     class Meta:
        model = Article
        fields = ["title", "cover_photo", "content"]
