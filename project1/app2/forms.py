from django import forms
from app1.models import Employee

# django forms-normal form,model form
class Employeeform(forms.Form):
    name=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Name','style':'color:red'}))
    salary=forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control','placeholder':'Salary'}))
    designation=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Designation'}))
    email=forms.EmailField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Email'}))
    phone=forms.IntegerField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Phone'}))



#model form

class EmployeeModelForm(forms.ModelForm):
    class Meta:
        model=Employee
        #if we want all of them then we add to the fields as __add__
        fields="__all__"
        # if we want all and no need one col we use the exclude
        # exclude=['phone']
        #if we want only one or more things we give it on the fields
        # fields=['name','salary']
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control','placeholder':'Name','style':'color:red'}),
            'salary':forms.NumberInput(attrs={'class':'form-control','placeholder':'salary','style':'color:red'}),
            'designation':forms.TextInput(attrs={'class':'form-control','placeholder':'Designation','style':'color:red'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'email','style':'color:red'}),
            'phone':forms.NumberInput(attrs={'class':'form-control','placeholder':'phone','style':'color:red'}),
        }
