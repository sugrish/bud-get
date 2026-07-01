from django import forms

class TotalBudgetForm(forms.Form):
    total_budget = forms.IntegerField(label="What is your total budget?", min_value=1)

class ActivityForm(forms.Form):
    activity = forms.CharField(label="Activity Name", max_length=100)
    budact = forms.IntegerField(label="Budget for Activity", min_value=1)
    deadline = forms.CharField(label="Deadline (e.g., Days or Date)", max_length=100)

class loginform(forms.Form):
    name = forms.CharField(label="User Name")
    email = forms.CharField(label="Email")
    age = forms.IntegerField(label="Age")
