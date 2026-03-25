from django import forms

class MarksheetForm(forms.Form):
    firstname = forms.CharField(label="First Name",min_length=3,max_length=20)
    lastname = forms.CharField(label="Last Name", min_length=3, max_length=20)
    rollno = forms.IntegerField(label="Roll number", max_value=300)
    physics = forms.IntegerField(label="Physics ",max_value=100)
    biology = forms.IntegerField(label="Biology ",max_value=100)
    maths = forms.IntegerField(label="Maths ",max_value=100)
    chemistry = forms.IntegerField(label="Chemistry ",max_value=100)
    english = forms.IntegerField(label="English ",max_value=100)
    informationtech = forms.IntegerField(label="IT ",max_value=100)



class EvenOddForm(forms.Form):
    number = forms.IntegerField(label='Enter Number')
