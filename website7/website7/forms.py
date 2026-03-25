from django import forms
from django.core import validators

# 3 method validation requests custom function
def check_size(value):
    if len(value) < 6:
        raise forms.ValidationError('Password must be more then 6 digits')


class StudentRegistration(forms.Form):
    name = forms.CharField(label="Enter Name")
    email = forms.CharField()

    #-------------------------------------------
    # 2 method validation for requests
    # password = forms.CharField(widget=forms.PasswordInput)

    # def clean_name(self):
    #     name = self.cleaned_data.get('name')
    #     if len(name) < 3:
    #         raise forms.ValidationError("Name is too short")
    #     return name

    # def clean_password(self):
    #     password = self.cleaned_data.get('password')
    #     if len(password)<8:
    #         raise forms.ValidationError("Password is to short")
    #     return password

    #----------------------------------------------
    # 3 method validation for requests
    # password = forms.CharField(widget=forms.PasswordInput, validators=[validators.MinLengthValidator(8)])


    #-----------------------------------------------
    # 3 method custom validation for requests
    password = forms.CharField(widget=forms.PasswordInput, validators=[check_size])


