from django import forms

class InputForm(forms.Form):
    a = forms.FloatField(label='Value A', required=True)
    b = forms.FloatField(label='Value B', required=True)
    c = forms.FloatField(label='Value C', required=True)
