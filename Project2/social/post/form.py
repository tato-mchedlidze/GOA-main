from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('description', 'image')

    def clean_description(self):
        description = self.cleaned_data.get('description')
        if not description or len(description) > 100:
            raise forms.ValidationError('აღწერა უნდა იყოს 1-დან 100 სიმბოლომდე!')
        return description
