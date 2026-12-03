from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'input-name'}))
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField(widget=forms.EmailInput(attrs={'style': 'color: blue;'}))
    age = forms.IntegerField(min_value=1)
    phone = forms.CharField(max_length=20)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'age', 'phone')

    def clean_username(self):
        username = self.cleaned_data.get('username')
        forbidden_chars = ['@', '#', '$']
        if any(char.isdigit() for char in username):
            raise forms.ValidationError('Username არ უნდა შეიცავდეს რიცხვს!')
        if any(char in forbidden_chars for char in username):
            raise forms.ValidationError('Username არ უნდა შეიცავდეს @, # ან $ სიმბოლოებს!')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError('Email აუცილებლად უნდა მთავრდებოდეს @gmail.com-ით!')
        return email

    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if len(password) < 8:
            raise forms.ValidationError('პაროლი უნდა შეიცავდეს მინიმუმ 8 სიმბოლოს!')
        if not any(char.isdigit() for char in password):
            raise forms.ValidationError('პაროლი უნდა შეიცავდეს მინიმუმ ერთ რიცხვს!')
        return password


class LoginForm(AuthenticationForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'age', 'phone', 'avatar')


# Forms requested in classwork
class ProductForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={'class': 'product-name'}))
    price = forms.DecimalField()
    quantity = forms.IntegerField()
    description = forms.CharField(widget=forms.Textarea)
    category = forms.CharField()


class StudentForm(forms.Form):
    name = forms.CharField()
    surname = forms.CharField()
    age = forms.IntegerField()
    email = forms.EmailField(widget=forms.EmailInput)
    grade = forms.CharField()
