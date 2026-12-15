from django import forms


class EmpRegistration(forms.Form):
    ename=forms.CharField()
    email=forms.EmailField()
 