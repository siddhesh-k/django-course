from django import forms

class StudentForm(forms.Form):
    firstname = forms.CharField(label="First Name",min_length=3,max_length=20,initial="first")
    lastname = forms.CharField(label="Last Name", min_length=3, max_length=20)
    email = forms.EmailField(label="Email",help_text="abc@xyz.com")
    subject = forms.Select(choices=("Maths","English","Science","History"))
    bio = forms.CharField(widget=forms.Textarea)
    uniqueId = forms.CharField(widget = forms.PasswordInput)
    gender = forms.RadioSelect(choices=("Male","Female"))
    age = forms.IntegerField()
    country = forms.CharField(label="country",initial="india",disabled='true')
