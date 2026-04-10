from django import forms
from .models import Document,Image1

class DocumentForm(forms.ModelForm):
    # name=forms.CharField(max_length=100)
    class Meta:
        model=Document
        fields=['file']

class ImageForm(forms.ModelForm):
    class Meta:
        model=Image1
        fields=['name','image']