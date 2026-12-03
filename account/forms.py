from django import forms
class registerForm(forms.Form):
    name=forms.CharField(max_length=25)
    password=forms.CharField(max_length=20,widget=forms.PasswordInput())
    email=forms.EmailField()
class loginForm(forms.Form):
    name= forms.CharField(max_length=25)
    password=forms.CharField(max_length=25,widget=forms.PasswordInput())
